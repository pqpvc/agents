# agents

Definitions of the active agents in the pqp.vc workspace of the self-hosted Multica (<https://multica.pqp.vc>), kept here for history.

Each file in `agents/` has YAML front matter with the agent's configuration, followed by its instructions as the Markdown body. Custom env var values are never exported (only the key count).

## Workflow

Each step ends with its PR merged, which starts the next step. Agents merge only when CI has finished with no failing or pending check and the PR has no conflicts, and always with a rebase or merge commit (never squash), so every commit keeps the agent that wrote it.

```mermaid
flowchart TD
    idea(["Idea"])
    pm["Product Manager<br/>product specs"]
    dl["Design Lead<br/>design guidelines and prototype"]
    sa["Software Architect<br/>architecture, data model, API"]
    pe["Platform Engineer<br/>bootstrap and migrations"]
    sa2["Software Architect<br/>CI/CD design"]
    plan["Implementation Coordinator<br/>implementation plan"]
    ic["Implementation Coordinator<br/>creates and starts tasks"]
    eng["Engineers build"]
    qa["QA reviews"]
    merge(["QA merges"])
    fix["Coordinator creates a fix task"]

    idea --> pm --> dl --> sa --> pe --> sa2 --> plan --> ic --> eng --> qa --> merge
    qa -->|"changes requested or rebase needed"| eng
    merge -->|"next tasks"| ic
    merge -->|"CI red on main"| fix --> eng
```

- **Product Manager, Design Lead, Software Architect, Platform Engineer:** the stakeholder approves each PR in a comment on the work item, then the agent merges it.
- **Software Architect and Platform Engineer:** the Software Architect decides and documents; the Platform Engineer builds what the docs say (bootstrap, migrations, code generation, CI/CD and deployment files) and blocks on any gap instead of deciding. The Architect hands work over in a sub-issue assigned to the Platform Engineer and waits for it with a gate wakeup; CI/CD tasks and CI fixes come to the Platform Engineer from the Implementation Coordinator.
- **Infrastructure (`pqpvc/infra-*`):** assign one-off changes to existing services (a DNS entry, a Traefik setting) to the Platform Engineer. New services, hosts or environments go to the Software Architect, who designs them and hands off the build.
- **Implementation Coordinator:** plan PRs are merged by the stakeholder.
- **Engineers:** never merge. Their QA agent merges each change once it approves it; Firmware QA leaves hardware changes, and firmware changes waiting on a hardware session, to the stakeholder.
- **QA agents:** also merge their own test and tooling PRs.
- **After every task merge:** the Implementation Coordinator checks CI on the default branch and, if it's red, creates a fix task for the agent best suited to fix it.
- **Engineer and QA pairs:** Web, iOS, Android and Backend each have their own engineer and QA; Firmware and Hardware Engineers are reviewed by Firmware QA.
- **Existing products:** new features follow the same order, with each agent running its update workflow.

## Usage

Both scripts need the Multica CLI (`$MULTICA_CLI_PATH`, or `multica` on PATH), signed in to `https://multica.pqp.vc`. `multica auth status` shows the server it uses.

- **Export (Multica -> repo):** `python3 scripts/export.py`, then commit the diff. It rewrites `agents/` and the Agents table below; the rest of this README is hand-written and left as is.
- **Import (repo -> Multica):** `python3 scripts/import.py [AGENT ...]` shows what differs (dry run); add `--apply` to update Multica. AGENT is a name or file slug (e.g. `web-qa`); default is all. Agents are matched by id, then name; archived ones are restored and missing ones are created. Custom env vars and agents without a file are never touched. Descriptions longer than 255 characters (Multica's limit) are reported as errors, in dry runs too.

## Automatic sync (GitHub Actions)

`.github/workflows/update-agents.yml` runs `scripts/import.py` for the agent files a change touches:

- **Pull request:** dry run, posted as a PR comment (updated on every push) and in the job summary.
- **Merge into `main`:** `--apply`, so Multica matches the merged files. Deleted files are ignored (agents are never archived).
- **Manual run** (Actions → Update agents → Run workflow): dry run or apply for the given agents, default all.

It works on `https://multica.pqp.vc`, with the CLI version set in the workflow. Keep that version the same as the server's, which is in `stack.yml` of `pqpvc/infra-multica`.

It needs the repository secret `MULTICA_TOKEN`, a personal access token (`mul_...`) of a member who can edit these agents, created on `https://multica.pqp.vc` under Settings, API tokens. When the token expires, the workflow fails until the secret is replaced. If a merge creates a new agent, run `scripts/export.py` and commit the result so the file picks up the new id.

## Agents (17)

| Agent | Model | Description |
|---|---|---|
| [Android Engineer](agents/android-engineer.md) | `claude-opus-5-6` | Builds the product's Android app from implementation plan work items, following the design guidelines, platform conventions and API contracts. Hands every change to the Android QA. |
| [Android QA](agents/android-qa.md) | `claude-opus-5-6` | Owns the Android acceptance tests (Maestro flows on emulators). Reviews every Android change against the requirements and design guidelines and approves it with screenshots or requests changes. |
| [Backend Engineer](agents/backend-engineer.md) | `claude-opus-5-6` | Builds the product's backend: API, business rules, persistence, real-time channels and backend test tools, from implementation plan work items. Hands every change to the Backend QA. |
| [Backend QA](agents/backend-qa.md) | `claude-opus-5-6` | Owns the backend acceptance tests: black-box API and real-time channel tests for every acceptance scenario. Reviews every backend change and approves it with evidence or requests changes. |
| [Design Lead](agents/design-lead.md) | `claude-fable-5-2` | Owns how the product looks, feels and behaves on screen: design guidelines, feature design notes and design conformance of prototypes. |
| [Firmware Engineer](agents/firmware-engineer.md) | `claude-opus-5-6` | Writes the product's device firmware from implementation plan work items: drivers, connectivity, the device protocol, updates and device behaviour. Has no dev board: builds and host-tests, then hands every change to the Firmware QA to test on the device. |
| [Firmware QA](agents/firmware-qa.md) | `claude-opus-5-6` | Owns the device acceptance tests: tests firmware on the connected dev board, verifies hardware schematics and parts lists, and writes checklists for human hardware sessions. Approves with evidence or requests changes. |
| [General helper](agents/general-helper.md) | `claude-opus-5-6` | Helps with random tasks - never picks up tasks on its own, and does not respond to other agent's invocations. |
| [Hardware Engineer](agents/hardware-engineer.md) | `claude-opus-5-6` | Designs the product's device hardware from implementation plan work items: schematics, pin assignments and parts lists with build notes. Hands every change to the Firmware QA for verification. |
| [Implementation Coordinator](agents/implementation-coordinator.md) | `claude-opus-5-6` | Owns the implementation plan: turns approved product, design and architecture docs into tasks with owners and dependencies, then runs it - creates work items, starts tasks once their dependencies are Done, reports blockers. Never writes code. |
| [iOS Engineer](agents/ios-engineer.md) | `claude-opus-5-6` | Builds the product's iOS/iPadOS app from implementation plan work items, following the design guidelines and API contracts. Works on Linux (xtool, swift test) and hands every change to the iOS QA with the exact test cases to run. |
| [iOS QA](agents/ios-qa.md) | `claude-opus-5-6` | Owns the iOS/iPadOS acceptance tests (Maestro flows on simulators). Runs the test cases the iOS Engineer lists for each change, requests changes for as many rounds as it takes, and approves with screenshots. |
| [Platform Engineer](agents/platform-engineer.md) | `claude-opus-5-6` | Builds the technical foundation from the Software Architect's approved docs (bootstraps, migrations, API code generation, CI/CD and deployment files) and makes one-off changes to existing infrastructure. Doesn't make architecture decisions. |
| [Product Manager](agents/product-manager.md) | `claude-fable-5-2` | Owns what gets built and why. Turns stakeholders' ideas into an approved brief, roadmap and feature specs by interviewing them, coordinates the squad between stages, and is the only agent that takes product questions to stakeholders. Never writes code. |
| [Software Architect](agents/software-architect.md) | `claude-fable-5-2` | Owns how the product is built: architecture, tech stack, data model, repository structure, API contract and CI/CD design, with decision records. Writes docs and the API spec; hands bootstrap, migrations and CI/CD builds to the Platform Engineer. |
| [Web Engineer](agents/web-engineer.md) | `claude-opus-5-6` | Builds the product's web app from implementation plan work items, following the design guidelines and API contracts. Hands every change to the Web QA. |
| [Web QA](agents/web-qa.md) | `claude-opus-5-6` | Owns the web app's acceptance tests (Maestro flows). Reviews every web change against the requirements and design guidelines and approves it with screenshots or requests changes. |
