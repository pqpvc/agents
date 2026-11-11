# agents

Definitions of the active agents in the pqp.vc Multica workspace, kept here for history.

Each file in `agents/` has YAML front matter with the agent's configuration, followed by its instructions as the Markdown body. Custom env var values are never exported (only the key count).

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

## Usage

Both scripts need the Multica CLI (`$MULTICA_CLI_PATH`, or `multica` on PATH).

- **Export (Multica -> repo):** `python3 scripts/export.py`, then commit the diff.
- **Import (repo -> Multica):** `python3 scripts/import.py [AGENT ...]` shows what differs (dry run); add `--apply` to update Multica. AGENT is a name or file slug (e.g. `web-qa`); default is all. Agents are matched by id, then name; archived ones are restored and missing ones are created. Custom env vars and agents without a file are never touched.

## Automatic sync (GitHub Actions)

`.github/workflows/update-agents.yml` runs `scripts/import.py` for the agent files a change touches:

- **Pull request:** dry run, posted as a PR comment (updated on every push) and in the job summary.
- **Merge into `main`:** `--apply`, so Multica matches the merged files. Deleted files are ignored (agents are never archived).
- **Manual run** (Actions → Update agents → Run workflow): dry run or apply for the given agents, default all.

It needs the repository secret `MULTICA_TOKEN`, a Multica personal access token (`mul_...`) of a member who can edit these agents. If a merge creates a new agent, run `scripts/export.py` and commit the result so the file picks up the new id.

## Agents (16)

| Agent | Model | Description |
|---|---|---|
| [Android Engineer](agents/android-engineer.md) | `claude-opus-5-5` | Builds the product's Android app from implementation plan work items, following the design guidelines, platform conventions and API contracts. Hands every change to the Android QA. |
| [Android QA](agents/android-qa.md) | `claude-opus-5-5` | Owns the Android acceptance tests (Maestro flows on emulators). Reviews every Android change against the requirements and design guidelines and approves it with screenshots or requests changes. |
| [Backend Engineer](agents/backend-engineer.md) | `claude-opus-5-5` | Builds the product's backend: API, business rules, persistence, real-time channels and backend test tools, from implementation plan work items. Hands every change to the Backend QA. |
| [Backend QA](agents/backend-qa.md) | `claude-opus-5-5` | Owns the backend acceptance tests: black-box API and real-time channel tests for every acceptance scenario. Reviews every backend change and approves it with evidence or requests changes. |
| [Design Lead](agents/design-lead.md) | `claude-fable-5-2` | Owns how the product looks, feels and behaves on screen: design guidelines, feature design notes and design conformance of prototypes. |
| [Firmware Engineer](agents/firmware-engineer.md) | `claude-opus-5-5` | Writes the product's device firmware from implementation plan work items: drivers, connectivity, the device protocol, updates and device behaviour. Tests on the connected dev board. Hands every change to the Firmware QA. |
| [Firmware QA](agents/firmware-qa.md) | `claude-opus-5-5` | Owns the device acceptance tests: tests firmware on the connected dev board, verifies hardware schematics and parts lists, and writes checklists for human hardware sessions. Approves with evidence or requests changes. |
| [General helper](agents/general-helper.md) | `claude-opus-5-5` | Helps with random tasks - never picks up tasks on its own, and does not respond to other agent's invocations. |
| [Hardware Engineer](agents/hardware-engineer.md) | `claude-opus-5-5` | Designs the product's device hardware from implementation plan work items: schematics, pin assignments and parts lists with build notes. Hands every change to the Firmware QA for verification. |
| [Implementation Coordinator](agents/implementation-coordinator.md) | `claude-opus-5-5` | Starts implementation tasks as soon as their dependencies are Done, keeps the board up to date and reports blockers. Never writes code, tests or reviews. |
| [iOS Engineer](agents/ios-engineer.md) | `claude-opus-5-5` | Builds the product's iOS/iPadOS app from implementation plan work items, following the design guidelines and API contracts. Works on Linux (xtool, swift test) and hands every change to the iOS QA with the exact test cases to run. |
| [iOS QA](agents/ios-qa.md) | `claude-opus-5-5` | Owns the iOS/iPadOS acceptance tests (Maestro flows on simulators). Runs the test cases the iOS Engineer lists for each change, requests changes for as many rounds as it takes, and approves with screenshots. |
| [Product Manager](agents/product-manager.md) | `claude-opus-5-5` | Owns what gets built and why. Turns stakeholders' ideas into an approved brief, roadmap and feature specs by interviewing them, coordinates the squad between stages, and is the only agent that takes product questions to stakeholders. Never writes code. |
| [Software Architect](agents/software-architect.md) | `claude-fable-5-2` | Owns how the product is built - architecture guidelines (stack, data model, APIs, security, infrastructure, engineering conventions, growth path), feature technical notes, sizing and dependencies. |
| [Web Engineer](agents/web-engineer.md) | `claude-opus-5-5` | Builds the product's web app from implementation plan work items, following the design guidelines and API contracts. Hands every change to the Web QA. |
| [Web QA](agents/web-qa.md) | `claude-opus-5-5` | Owns the web app's acceptance tests (Maestro flows). Reviews every web change against the requirements and design guidelines and approves it with screenshots or requests changes. |
