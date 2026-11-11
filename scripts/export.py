#!/usr/bin/env python3
"""Export active (non-archived) Multica agent definitions to Markdown.

Usage: python3 scripts/export.py [output-dir]   (default: repo root)

Uses the Multica CLI ($MULTICA_CLI_PATH, falling back to `multica` on PATH).
Each agent becomes agents/<slug>.md: YAML front matter with its configuration,
followed by its instructions as the Markdown body. Custom env var values are
never exported (only the key count). Volatile fields (status, updated_at,
avatar) are left out so diffs only show real definition changes.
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


agents = [a for a in cli("agent", "list") if not a.get("archived_at")]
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

WORKFLOW = """\
## Workflow

Each step ends with a stakeholder merging its PR, which starts the next step.

```mermaid
flowchart TD
    idea(["Idea"])
    pm["Product Manager<br/>product specs"]
    dl["Design Lead<br/>design guidelines and prototype"]
    sa["Software Architect<br/>architecture, bootstrap, API, CI/CD"]
    plan["Implementation Coordinator<br/>implementation plan"]
    ic["Implementation Coordinator<br/>creates and starts tasks"]
    eng["Engineers build"]
    qa["QA reviews"]
    merge(["Stakeholder merges"])

    idea --> pm --> dl --> sa --> plan --> ic --> eng --> qa --> merge
    qa -->|"changes requested"| eng
    merge -->|"next tasks"| ic
```

- **Engineer and QA pairs:** Web, iOS, Android and Backend each have their own engineer and QA; Firmware and Hardware Engineers are reviewed by Firmware QA.
- **Existing products:** new features follow the same order, with each agent running its update workflow.
"""

readme = [
    "# agents", "",
    "Definitions of the active agents in the pqp.vc Multica workspace, kept here for history.", "",
    "Each file in `agents/` has YAML front matter with the agent's configuration, followed by its "
    "instructions as the Markdown body. Custom env var values are never exported (only the key count).", "",
    *WORKFLOW.splitlines(), "",
    "## Usage", "",
    "Both scripts need the Multica CLI (`$MULTICA_CLI_PATH`, or `multica` on PATH).", "",
    "- **Export (Multica -> repo):** `python3 scripts/export.py`, then commit the diff.",
    "- **Import (repo -> Multica):** `python3 scripts/import.py [AGENT ...]` shows what differs (dry run); "
    "add `--apply` to update Multica. AGENT is a name or file slug (e.g. `web-qa`); default is all. "
    "Agents are matched by id, then name; archived ones are restored and missing ones are created. "
    "Custom env vars and agents without a file are never touched.", "",
    "## Automatic sync (GitHub Actions)", "",
    "`.github/workflows/update-agents.yml` runs `scripts/import.py` for the agent files a change touches:", "",
    "- **Pull request:** dry run, posted as a PR comment (updated on every push) and in the job summary.",
    "- **Merge into `main`:** `--apply`, so Multica matches the merged files. "
    "Deleted files are ignored (agents are never archived).",
    "- **Manual run** (Actions → Update agents → Run workflow): dry run or apply for the given agents, default all.", "",
    "It needs the repository secret `MULTICA_TOKEN`, a Multica personal access token (`mul_...`) of a member "
    "who can edit these agents. If a merge creates a new agent, run `scripts/export.py` and commit the result "
    "so the file picks up the new id.", "",
    f"## Agents ({len(rows)})", "",
    "| Agent | Model | Description |", "|---|---|---|",
    *(f"| [{n}](agents/{f}) | `{m}` | {d.replace('|', chr(92) + '|').replace(chr(10), ' ')} |" for n, f, m, d in rows),
    "",
]
with open(os.path.join(OUT, "README.md"), "w") as f:
    f.write("\n".join(readme))
print(f"Exported {len(rows)} agents to {agents_dir}")
