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

How a new product goes from idea to shipped code. Every PR is merged by a stakeholder, and each merge is the gate to the next step.

```mermaid
flowchart TD
    idea(["Stakeholder: rough idea for a new product"])

    subgraph PM["1 · Product Manager: new product kickoff"]
        pm1["Question rounds, up to 10 per round,<br/>until nothing is open"]
        pm2["Specs PR: feature index, FEAT-XXXX, UC-XXXX<br/>(final PR)"]
        pm1 --> pm2
    end

    subgraph DL["2 · Design Lead: new product design kickoff"]
        dl1["Stage 1: discovery questions"]
        dl2["Stage 2: design guidelines PR"]
        dl3["Stage 3: clickable prototype PR, mock data only<br/>(final PR)"]
        dl1 --> dl2
        dl2 -->|"merged"| dl3
    end

    subgraph SA["3 · Software Architect: new product architecture kickoff"]
        sa1["Stage 1: discovery questions"]
        sa2["Stage 2: architecture overview and tech stack"]
        sa3["Stage 3: data model"]
        sa4["Stage 4: repository structure"]
        sa5["Stage 5: bootstrap and initial migrations"]
        sa6["Stage 6: API design and spec"]
        sa7["Stage 7: CI/CD workflows<br/>(final PR)"]
        sa1 --> sa2
        sa2 -->|"merged"| sa3
        sa3 -->|"merged"| sa4
        sa4 -->|"merged"| sa5
        sa5 -->|"merged"| sa6
        sa6 -->|"merged"| sa7
    end

    plan["Implementation plan: roster, milestones,<br/>task catalog, task workflow<br/>⚠️ no agent owns writing it yet"]

    subgraph IC["4 · Implementation Coordinator"]
        ic1["Plan check"]
        icb["Parent Blocked:<br/>stakeholder fixes the plan"]
        ic2["Preview: team work items and task table"]
        ic3["Create team work items and tasks in Backlog,<br/>plus a Done wakeup per task"]
        ic4["Start every ready task:<br/>Backlog → Todo"]
        ic1 -->|"something missing"| icb
        icb --> ic1
        ic1 --> ic2
        ic2 -->|"stakeholder approves"| ic3
        ic3 --> ic4
    end

    subgraph TASK["5 · Each task: engineer and QA"]
        en1["Engineer: implement with tests, open PR"]
        ci{"CI"}
        qa1["QA: acceptance tests,<br/>design and regression checks"]
        rev["In Review, assigned to the stakeholder"]
        tdone["Stakeholder merges and sets Done"]
        en1 --> ci
        ci -->|"red: fix"| en1
        ci -->|"green: hand-off"| qa1
        qa1 -->|"changes requested"| en1
        qa1 -->|"approved"| rev
        rev --> tdone
    end

    final(["All tasks Done:<br/>final summary, parent → In Review"])

    idea --> pm1
    pm2 -->|"merged: Done"| dl1
    dl3 -->|"merged: Done"| sa1
    sa7 -->|"merged: Done"| plan
    plan --> ic1
    ic4 --> en1
    tdone -->|"wakeup"| ic4
    tdone -->|"last task"| final

    classDef gap fill:#fff4ce,stroke:#d4a106,color:#000
    class plan gap
```

- **Design and architecture order:** the Architect works from approved product *and* design docs, so design usually goes first. Both only need the PM's specs merged, so they can also run in parallel.
- **PR links:** only the final PR of a workflow carries the work item's key, because merging it marks the work item Done. Intermediate PRs (design Stage 2, architecture Stages 2 to 6) are linked to their own `Stage N` sub-issues.
- **Engineer and QA pairs:** Web Engineer → Web QA, iOS Engineer → iOS QA, Android Engineer → Android QA, Backend Engineer → Backend QA, Firmware Engineer and Hardware Engineer → Firmware QA.
- **Blocked:** any agent that is stuck sets its work item to Blocked and mentions the stakeholder. Product questions always go through the Product Manager.
- **Existing products:** a new feature follows the same order. Each agent runs its update workflow (PM: product improvement; Design Lead: feature design; Architect: architecture update), usually with a single PR.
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
