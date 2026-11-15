# Implementation plan: <Product name> <increment, e.g. v1>

<!--
Template guidance (delete all HTML comments in the final document):
- Written by the Implementation Coordinator, from the approved product, design and architecture docs.
- The coordinator runs this plan as written: every task, owner, milestone and dependency here becomes a work item. Anything not in the plan doesn't happen.
- Agent names must be the exact Multica agent names.
- Every value in this template is an example.
-->

| Field | Value |
| --- | --- |
| Status | Draft / In review / Approved |
| Owner | Implementation Coordinator |
| Last updated | YYYY-MM-DD |
| Source | <!-- plan work item key and title, e.g. PQP-123 "Implementation plan" --> |
| Inputs | [Feature index](../product/feature-index.md) · [Design guidelines](../design/design-guidelines.md) · [Architecture overview](../architecture/architecture-overview.md) · [API design](../architecture/api-design.md) · [CI/CD](../architecture/ci-cd.md) |

<!-- 2–3 sentences: what this plan delivers and what it doesn't change (no product, design or architecture decisions). -->

## 1. How the plan works

- **One task = one pull request = one Multica work item.** Each task has an ID (`B-03`, `W-05`, …), the use cases it delivers, and the tasks it depends on.
- **A task starts only when every task it depends on is Done.** Done means its PR is merged into `main`.
- **Tracks.** <!-- e.g. `T` test and delivery setup, `B` backend, `W` web, `I` iOS, `A` Android, `F` firmware, `H` hardware, `X` integration and release -->

## 2. Agents

| Track | Engineer | QA agent | Runtime |
| --- | --- | --- | --- |
| Backend (`B`) | `Backend Engineer` | `Backend QA` | Any |
| Web (`W`) | `Web Engineer` | `Web QA` | Any |
| <!-- one row per track --> | | | |
| All | `Implementation Coordinator`: starts tasks, tracks progress, reports blockers | | Any |

## 3. Milestones

Each milestone is one stage, so the board shows how many tasks of each milestone are done. Stages group tasks for tracking only: a task starts when its own dependencies are Done, not when the previous milestone is complete.

| Stage | Milestone | Outcome | Tasks |
| --- | --- | --- | --- |
| 1 | M0 Foundations | <!-- what the stakeholder can check when it's done --> | T-01 to T-05 |
| 2 | M1 <name> | | |

## 4. Dependency diagram

```mermaid
flowchart LR
    T01[T-01 Test harness] --> B01[B-01 First API feature]
    B01 --> W01[W-01 First web feature]
```

## 5. Task catalog

<!-- One table per track. "Delivers" lists the use cases (or requirements) the task delivers end to end on its platform. Every use case of the product docs appears at least once per platform it applies to. -->

### T: Test and delivery setup

| ID | Task | Delivers | Depends on | Owner | Milestone | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | <!-- scope, specific enough to build without guessing --> | — | — | Web QA | M0 | Smoke flow screenshots |

### B: Backend

| ID | Task | Delivers | Depends on | Owner | Milestone | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| B-01 | | UC-0001, UC-0002 | T-01 | Backend Engineer | M1 | Acceptance test log |

## 6. Task workflow and QA

### Steps

1. **Start.** The coordinator moves the task from Backlog to Todo, which starts its owner.
2. **Build.** The engineer implements the task with its tests, opens a PR titled with the work item's key, and fixes CI until it's green.
3. **Hand-off.** The engineer assigns the work item to the track's QA agent, with what changed and how to run it.
4. **QA.** The QA agent writes the acceptance tests for the task's scenarios on the same PR, runs them, and approves or requests changes. There is no limit on review rounds: the work item is blocked only when an agent needs a stakeholder's input.
5. **Approved.** The QA agent posts the evidence and merges the PR once CI is green and it has no conflicts (a PR with conflicts goes back to the engineer for a rebase). Merging moves the work item to Done. Hardware PRs are merged by the stakeholder after the QA agent approves them.
6. **Next.** The coordinator checks CI on `main` after the merge and creates a fix task if it's red, then starts every task that is now ready.

**Blockers.** An agent that can't go on moves the work item to Blocked and tells the stakeholder what is blocking it and what it needs.

### Verification tasks

A verification task (full regression, acceptance session) checks merged work and never has a PR of its own.

- **Per platform.** A regression run by several QA agents is one regression work item, assigned to the stakeholder, with one platform regression item per QA agent (`<task ID> <platform> Regression Testing`). Each QA agent runs, fails and finishes its own platform. A verification task run by one QA agent or by the stakeholder stays a single work item.
- **Failures.** The QA agent posts a numbered failure list on its platform regression item and mentions the Implementation Coordinator. The coordinator creates one `FIX-<n> <platform>: <description>` work item per failure under the regression item of the **failing** platform, even when another platform found it. QA agents' own test fixes are fix work items too, owned by the QA agent.
- **Re-runs.** Each fix is added to the "Depends on" list of the failing platform's regression item and of the finder's, which go back to Backlog. When their fixes are Done, the coordinator restarts them: the QA agent re-runs the failed scenarios, then a full run of its platform.
- **Done.** After a clean full run, the QA agent moves its platform regression item to In Review for the stakeholder, who sets it to Done. When every platform regression item is Done, the coordinator moves the regression work item to In Review, and the stakeholder sets it to Done.

### Evidence

| Platform | Evidence the QA agent posts |
| --- | --- |
| Web | <!-- e.g. screenshots per acceptance scenario, light and dark theme, test report --> |
| Backend | <!-- e.g. acceptance and contract test logs --> |

## 7. Acceptance tests

<!-- Tooling per platform, who owns the tests, naming and tagging, test data, what runs in CI. Every acceptance scenario has an owner; scenarios no tool can test are marked as manual checks with the task that covers them. -->

## 8. Coverage matrix

| Use case | Backend | Web | <!-- one column per platform --> |
| --- | --- | --- | --- |
| UC-0001 <name> | B-01 | W-01 | |

## 9. Assumptions

| ID | Assumption | Impact if wrong |
| --- | --- | --- |
| PLAN-ASM-01 | Each task fits in one reviewable PR. | More tasks; dependencies need updating. |

## 10. Open questions

| # | Question | Answer or suggested answer | Status |
| --- | --- | --- | --- |
| Q1 | | | Open / Decided |
