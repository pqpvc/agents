# CI/CD: <Product name>

<!--
Template guidance (delete all HTML comments in the final document):
- Workflows must call the standard scripts from the repository structure doc, so CI runs what developers run locally.
- Secrets by name only, never values.
- Every value in this template is an example.
-->

| Field | Value |
| ----- | ----- |
| Status | Draft / In review / Approved |
| Last updated | YYYY-MM-DD |
| CI/CD provider | <!-- e.g. GitHub Actions --> |
| Repository structure | [repository-structure.md](repository-structure.md) |

## Summary

<!-- 2–4 sentences: how code goes from a PR to production, and what blocks a merge. -->

## Pipeline overview

```mermaid
flowchart LR
    pr[Pull request] --> checks{PR checks}
    checks -- fail --> fix[Fix and push]
    checks -- pass --> preview[Preview deploy]
    preview --> review[Review + merge]
    review --> main[Push to main]
    main --> staging[Deploy to staging]
    staging --> release{Release tag}
    release --> prod[Deploy to production]
```

## Environments

| Environment | Deployed when | Approval needed | URL / target |
| ----------- | ------------- | --------------- | ------------ |
| Preview | Every PR | No | |
| Staging | Merge to `main` | No | |
| Production | Release tag `v*` | Yes, stakeholder | |

## Workflows

<!-- Repeat for every workflow. -->

### `ci-api`: Backend API checks

| Field | Value |
| ----- | ----- |
| File | `.github/workflows/ci-api.yml` |
| Trigger | Pull request, push to `main` |
| Path filter | `apps/api/**`, `packages/api-types/**` |
| Runs on | <!-- e.g. ubuntu-latest --> |
| Expected duration | < 5 min |
| Blocks merge | Yes |

**Steps:**

1. Checkout and restore cache
2. Install toolchain (pinned version)
3. `lint`
4. `build`
5. `test` (with a PostgreSQL service container)

**Secrets:** none

## Quality gates

| Gate | Applies to | Tool | Blocks merge | Threshold |
| ---- | ---------- | ---- | ------------ | --------- |
| Lint / format | All | | Yes | 0 errors |
| Type-check | | | Yes | |
| Unit tests | All | | Yes | All pass |
| Coverage | | | No (report only) | |
| Dependency vulnerabilities | All | | Yes | No high/critical |
| Secret scanning | All | | Yes | |

## Deployment

<!-- Repeat per deployable subcomponent. -->

### `api`

- **Target:** <!-- e.g. container on Fly.io -->
- **Artifact:** <!-- e.g. Docker image tagged with commit SHA -->
- **Database migrations:** <!-- when they run, and how a failed migration is handled -->
- **Rollback:** <!-- how to go back to the previous version, and how long it takes -->
- **Health check:** <!-- e.g. GET /health must return 200 before traffic switches -->

## Mobile and firmware releases

<!-- Delete if not applicable. -->

| Subcomponent | Signing | Distribution | Trigger | Approval |
| ------------ | ------- | ------------ | ------- | -------- |
| `ios` | <!-- e.g. App Store Connect API key + match --> | TestFlight → App Store | Tag `ios-v*` | Stakeholder |
| `firmware` | <!-- e.g. secure boot key --> | <!-- e.g. OTA via S3 + release artifacts --> | Tag `fw-v*` | Stakeholder |

## Secrets

| Name | Used by workflow | Stored in | Rotation |
| ---- | ---------------- | --------- | -------- |
| `DEPLOY_TOKEN` | `deploy-api` | GitHub environment secret (production) | |

## Scheduled and maintenance workflows

| Workflow | Schedule | Purpose |
| -------- | -------- | ------- |
| Dependency updates | Weekly | <!-- e.g. Renovate / Dependabot --> |

## Assumptions

| Assumption | Impact if wrong |
| ---------- | --------------- |
| | |

## Open questions

| # | Question | Raised by | Status |
| - | -------- | --------- | ------ |
| 1 | | | Open / Answered |
