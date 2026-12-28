#!/usr/bin/env python3
"""Configure Multica agents from the definitions in agents/*.md (reverse of export.py).

Usage:
  python3 scripts/import.py [AGENT ...]          # dry run: show what would change
  python3 scripts/import.py --apply [AGENT ...]  # actually update Multica

AGENT can be an agent name, file slug (e.g. web-qa) or path; default is all files.

Each file is matched to a Multica agent by `id`, falling back to `name`. Matched agents
are updated field by field (only fields that differ are sent); archived matches are
restored first; files with no match create a new agent (its new id is printed - re-run
export.py afterwards so the repo picks it up).

Managed fields: name, description, instructions, model, thinking_level, service_tier,
runtime, permission_mode + invocation_targets, max_concurrent_tasks, custom_args,
runtime_config, mcp_config, conversation_starters and skills (matched by skill name).
Not managed: custom env vars (never exported) and disabled_runtime_skills (no CLI
support; differences are reported but not applied). Agents that exist in Multica but
have no file are left alone.

Each file is first checked for values Multica would reject (a description over 255
characters, unknown skills or runtime); dry runs report these as errors too.

Uses the Multica CLI ($MULTICA_CLI_PATH, falling back to `multica` on PATH).
"""
import argparse, difflib, glob, json, os, re, subprocess, sys

CLI = os.environ.get("MULTICA_CLI_PATH") or "multica"
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MAX_DESCRIPTION = 255  # Multica rejects longer agent descriptions


def cli(*args, stdin=None):
    r = subprocess.run([CLI, *args, "--output", "json"], input=stdin, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"multica {' '.join(args[:3])} failed: {r.stderr.strip() or r.stdout.strip()}")
    return json.loads(r.stdout) if r.stdout.strip() else None


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def parse(path):
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing front matter")
    front, body = text[4:].split("\n---\n", 1)
    d = {}
    for line in front.splitlines():
        if line.strip():
            k, v = line.split(": ", 1)
            d[k] = json.loads(v)
    d["instructions"] = body.strip("\n")
    return d


def targets(ts):
    return sorted((t["target_type"], t["target_id"]) for t in ts or [])


def access_flags(want, workspace_id):
    flags = ["--permission-mode", want["permission_mode"]]
    if want["permission_mode"] == "public_to":
        for kind, tid in targets(want["invocation_targets"]):
            if kind == "workspace":
                if tid != workspace_id:
                    raise ValueError(f"invocation target is another workspace ({tid})")
                flags.append("--public-to-workspace")
            elif kind in ("member", "user"):
                flags += ["--public-to-member", tid]
            else:
                raise ValueError(f"unsupported invocation target type {kind!r}")
    return flags


def short(v, n=70):
    s = v if isinstance(v, str) else json.dumps(v)
    s = s.replace("\n", "\\n")
    return s if len(s) <= n else s[:n] + f"... ({len(s)} chars)"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("agents", nargs="*", help="agent names, slugs or file paths (default: all)")
    ap.add_argument("--apply", action="store_true", help="make the changes (default is a dry run)")
    args = ap.parse_args()

    files = sorted(glob.glob(os.path.join(REPO, "agents", "*.md")))
    defs = [(f, parse(f)) for f in files]
    if args.agents:
        wanted = {slug(os.path.splitext(os.path.basename(a))[0]) for a in args.agents}
        defs = [(f, d) for f, d in defs if slug(d["name"]) in wanted or slug(os.path.basename(f)[:-3]) in wanted]
        found = {slug(d["name"]) for _, d in defs} | {slug(os.path.basename(f)[:-3]) for f, _ in defs}
        if wanted - found:
            sys.exit(f"No agent file for: {', '.join(sorted(wanted - found))}")

    live = cli("agent", "list", "--include-archived")
    by_id = {a["id"]: a for a in live}
    by_name = {}
    for a in sorted(live, key=lambda a: bool(a["archived_at"])):  # prefer active on name clash
        by_name.setdefault(a["name"], a)
    skills = {s["name"]: s["id"] for s in cli("skill", "list")}
    runtimes = {r["id"] for r in cli("runtime", "list")}

    mode = "APPLY" if args.apply else "DRY RUN (pass --apply to make changes)"
    print(f"{mode}: {len(defs)} agent file(s)\n")
    changed = errors = 0
    for path, want in defs:
        label = f"{want['name']} ({os.path.basename(path)})"
        try:
            n = len(want.get("description") or "")
            if n > MAX_DESCRIPTION:
                raise ValueError(f"description is {n} characters, Multica allows at most {MAX_DESCRIPTION}")
            missing = [s["name"] for s in want["skills"] if s["name"] not in skills]
            if missing:
                raise ValueError(f"skills not in workspace: {', '.join(missing)}")
            skill_ids = sorted(skills[s["name"]] for s in want["skills"])
            if want["runtime"]["id"] not in runtimes:
                raise ValueError(f"runtime {want['runtime']['id']} ({want['runtime']['name']}) not found")

            have = by_id.get(want["id"]) or by_name.get(want["name"])
            if have is not None:
                # `agent list` rows leave out instructions and skill descriptions; get the full agent.
                have = cli("agent", "get", have["id"])
            simple = {  # front matter key -> update flag
                "name": "--name", "description": "--description", "instructions": "--instructions",
                "model": "--model", "thinking_level": "--thinking-level", "service_tier": "--service-tier",
                "max_concurrent_tasks": "--max-concurrent-tasks",
            }
            jsonish = {"custom_args": "--custom-args", "runtime_config": "--runtime-config",
                       "conversation_starters": "--conversation-starters"}

            if have is None:
                print(f"+ {label}: CREATE (no agent with this id or name)")
                cmd = ["agent", "create", "--runtime-id", want["runtime"]["id"]]
                cmd += [x for k, fl in simple.items() if want.get(k) not in (None, "") for x in (fl, str(want[k]))]
                cmd += [x for k, fl in jsonish.items() if want.get(k) for x in (fl, json.dumps(want[k]))]
                cmd += access_flags(want, live[0]["workspace_id"] if live else None)
                changed += 1
                if args.apply:
                    stdin = None
                    if want.get("mcp_config"):
                        cmd.append("--mcp-config-stdin")
                        stdin = json.dumps(want["mcp_config"])
                    new = cli(*cmd, stdin=stdin)
                    if skill_ids:
                        cli("agent", "skills", "set", new["id"], "--skill-ids", ",".join(skill_ids))
                    print(f"  created with id {new['id']} - run scripts/export.py to record it")
                continue

            cmd, notes, stdin = [], [], None
            if have["archived_at"]:
                notes.append("restore from archive")
            for k, fl in simple.items():
                if want.get(k) != have.get(k) and not (k == "instructions" and want[k] == (have[k] or "").strip("\n")):
                    if k == "instructions":
                        diff = list(difflib.unified_diff((have[k] or "").splitlines(), want[k].splitlines(),
                                                         "multica", "repo", n=1, lineterm=""))[2:]
                        more = f"\n      ... {len(diff) - 40} more diff lines" if len(diff) > 40 else ""
                        notes.append("instructions:\n      " + "\n      ".join(diff[:40]) + more)
                    else:
                        notes.append(f"{k}: {short(have.get(k))} -> {short(want.get(k))}")
                    cmd += [fl, str(want[k] if want[k] is not None else "")]
            for k, fl in jsonish.items():
                if (want.get(k) or None) != (have.get(k) or None):
                    notes.append(f"{k}: {short(have.get(k))} -> {short(want.get(k))}")
                    cmd += [fl, json.dumps(want[k] if want[k] is not None else ([] if k != "runtime_config" else {}))]
            if want["runtime"]["id"] != have["runtime_id"]:
                notes.append(f"runtime: {have['runtime_id']} -> {want['runtime']['id']} ({want['runtime']['name']})")
                cmd += ["--runtime-id", want["runtime"]["id"]]
            if (want["permission_mode"], targets(want["invocation_targets"])) != (have["permission_mode"], targets(have["invocation_targets"])):
                notes.append(f"access: {have['permission_mode']} {targets(have['invocation_targets'])} -> "
                             f"{want['permission_mode']} {targets(want['invocation_targets'])}")
                cmd += access_flags(want, have["workspace_id"])
            if have.get("mcp_config_redacted"):
                notes.append("mcp_config: live value is redacted, skipping comparison")
            elif (want.get("mcp_config") or None) != (have.get("mcp_config") or None):
                notes.append("mcp_config: differs (values not shown)")
                cmd.append("--mcp-config-stdin")
                stdin = json.dumps(want["mcp_config"]) if want.get("mcp_config") else "null"
            skills_changed = skill_ids != sorted(s["id"] for s in have["skills"])
            if skills_changed:
                notes.append(f"skills: {sorted(s['name'] for s in have['skills'])} -> {sorted(s['name'] for s in want['skills'])}")
            if sorted(want.get("disabled_runtime_skills") or []) != sorted(have.get("disabled_runtime_skills") or []):
                print(f"! {label}: disabled_runtime_skills differ - not supported by the CLI, change it in the UI")

            if not notes:
                print(f"= {label}: up to date")
                continue
            changed += 1
            print(f"~ {label}:")
            for n in notes:
                print(f"    {n}")
            if args.apply:
                if have["archived_at"]:
                    cli("agent", "restore", have["id"])
                if cmd:
                    cli("agent", "update", have["id"], *cmd, stdin=stdin)
                if skills_changed:
                    cli("agent", "skills", "set", have["id"], "--skill-ids", ",".join(skill_ids))
                print("  applied")
        except Exception as e:  # keep going with the other agents
            errors += 1
            print(f"x {label}: ERROR {e}")

    verb = "changed" if args.apply else "would change"
    print(f"\n{changed} agent(s) {verb}, {errors} error(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
