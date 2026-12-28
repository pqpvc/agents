#!/usr/bin/env python3
"""Export active (non-archived) Multica agent definitions to Markdown.

Usage: python3 scripts/export.py [output-dir]   (default: repo root)

Uses the Multica CLI ($MULTICA_CLI_PATH, falling back to `multica` on PATH).
Each agent becomes agents/<slug>.md: YAML front matter with its configuration,
followed by its instructions as the Markdown body. Custom env var values are
never exported (only the key count). Volatile fields (status, updated_at,
avatar) are left out so diffs only show real definition changes. In README.md only
the "## Agents" table is regenerated; the rest of the README is left as written.
"""
import json, os, re, shutil, subprocess, sys

CLI = os.environ.get("MULTICA_CLI_PATH") or "multica"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def cli(*args):
    return json.loads(subprocess.run([CLI, *args, "--output", "json"], check=True, capture_output=True, text=True).stdout)


def slug(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")


def y(v):
    return json.dumps(v, ensure_ascii=False)  # JSON scalars/flow collections are valid YAML


# `agent list` rows leave out instructions and skill descriptions, so get each agent in full.
agents = [cli("agent", "get", a["id"]) for a in cli("agent", "list") if not a.get("archived_at")]
runtimes = {r["id"]: r for r in cli("runtime", "list")}

agents_dir = os.path.join(OUT, "agents")
shutil.rmtree(agents_dir, ignore_errors=True)  # so deleted/renamed agents disappear
os.makedirs(agents_dir)

rows = []
for a in sorted(agents, key=lambda x: x["name"].lower()):
    fn = slug(a["name"]) + ".md"
    rt = runtimes.get(a["runtime_id"], {})
    fm = [
        ("name", a["name"]), ("id", a["id"]), ("description", a["description"]),
        ("model", a["model"]), ("thinking_level", a["thinking_level"]),
        ("service_tier", a["service_tier"]),
        ("runtime", {"id": a["runtime_id"], "name": rt.get("name"), "provider": rt.get("provider"),
                     "mode": a["runtime_mode"], "bound": a["runtime_bound"]}),
        ("visibility", a["visibility"]), ("permission_mode", a["permission_mode"]),
        ("max_concurrent_tasks", a["max_concurrent_tasks"]),
        ("invocation_targets", a["invocation_targets"]),
        ("skills", [{"name": s["name"], "enabled": s["enabled"], "description": s["description"]} for s in a["skills"]]),
        ("disabled_runtime_skills", a["disabled_runtime_skills"]),
        ("custom_args", a["custom_args"]), ("runtime_config", a["runtime_config"]),
        ("mcp_config", a["mcp_config"]), ("custom_env_key_count", a["custom_env_key_count"]),
        ("conversation_starters", a["conversation_starters"]),
        ("created_at", a["created_at"]),
    ]
    front = "\n".join(["---", *(f"{k}: {y(v)}" for k, v in fm), "---", ""])
    with open(os.path.join(agents_dir, fn), "w") as f:
        f.write(front + "\n" + (a["instructions"] or "").rstrip() + "\n")
    rows.append((a["name"], fn, a["model"], a["description"]))

# Only the "## Agents" section of README.md is generated; everything else is hand-written
# and kept as is. The section runs from its heading to the next "## " heading or the end.
table = "\n".join([
    f"## Agents ({len(rows)})", "",
    "| Agent | Model | Description |", "|---|---|---|",
    *(f"| [{n}](agents/{f}) | `{m}` | {d.replace('|', chr(92) + '|').replace(chr(10), ' ')} |" for n, f, m, d in rows),
    "",
])
readme_path = os.path.join(OUT, "README.md")
try:
    readme = open(readme_path).read()
except FileNotFoundError:
    readme = "# agents\n"
m = re.search(r"^## Agents \(\d+\)\n(?:(?!## ).*\n?)*", readme, re.M)
if m:
    readme = readme[:m.start()] + table + ("\n" if readme[m.end():] else "") + readme[m.end():]
else:
    readme = readme.rstrip("\n") + "\n\n" + table
with open(readme_path, "w") as f:
    f.write(readme)
print(f"Exported {len(rows)} agents to {agents_dir}")
