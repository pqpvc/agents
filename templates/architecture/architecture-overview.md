# Architecture overview: <Product name>

<!--
Template guidance (delete all HTML comments in the final document):
- Single source of truth for subcomponents, tech stack and how they communicate.
- Every value in this template is an example. Replace it with what fits the product.
- Always pin versions and note licenses.
-->

| Field | Value |
| ----- | ----- |
| Status | Draft / In review / Approved |
| Last updated | YYYY-MM-DD |
| Product docs | [Feature index](../product/feature-index.md) |
| Design docs | [Design guidelines](../design/design-guidelines.md) |

## Summary

<!-- 3–5 sentences: what the product is, which subcomponents it has, the overall shape of the architecture (e.g. "SPA + REST API + PostgreSQL, deployed on managed services"). -->

## Subcomponents

| ID | Subcomponent | Purpose | Platforms / runtime | Location in repo |
| -- | ------------ | ------- | ------------------- | ---------------- |
| `api` | Backend API | Business logic, persistence, auth | Linux container | `apps/api` |
| `web` | Web app | Main user-facing app | Modern browsers (last 2 versions) | `apps/web` |
| `ios` | iOS app | Native mobile client | iOS 17+ | `apps/ios` |

## Tech stack per subcomponent

<!-- Repeat this section for every subcomponent in the table above. -->

### `api`: Backend API

| Concern | Choice | Version | License | Notes |
| ------- | ------ | ------- | ------- | ----- |
| Language | Rust | 1.82 (stable) | MIT/Apache-2.0 | |
| Framework | Axum | 0.7 | MIT | |
| Key libraries | SQLx, Tokio, Serde | | | |
| Runtime / build | Cargo workspace | | | |
| Testing | `cargo test` + integration tests against a real DB | | | |
| Lint / format | Clippy, rustfmt | | | |
| Hosting / deploy target | <!-- e.g. container on Fly.io --> | | | |

**Responsibilities:** <!-- what this subcomponent owns, and what it explicitly does NOT do -->

**Exposes:** <!-- e.g. REST API over HTTPS at /api/v1, WebSocket at /ws -->

**Depends on:** <!-- other subcomponents, shared infrastructure, external services -->

## Shared infrastructure

| Concern | Choice | Managed / self-hosted | Used by | Notes |
| ------- | ------ | --------------------- | ------- | ----- |
| Primary database | PostgreSQL 17 | Managed | `api` | |
| Cache | <!-- e.g. Redis, or "none for now" --> | | | |
| Queue / background jobs | | | | |
| File / media storage | | | | |
| Authentication | | | | |
| Email / push notifications | | | | |
| Observability (logs, metrics, errors) | | | | |

## External services

| Service | Purpose | Used by | Cost model | Lock-in risk |
| ------- | ------- | ------- | ---------- | ------------ |
| | | | | Low / Medium / High |

## Communication diagram

<!-- Every subcomponent, shared infrastructure piece and external service. Label each arrow with the protocol. -->

```mermaid
flowchart LR
    user([User])
    web[Web app]
    ios[iOS app]
    api[Backend API]
    db[(PostgreSQL)]
    email[[Email provider]]

    user --> web
    user --> ios
    web -- REST / HTTPS --> api
    ios -- REST / HTTPS --> api
    api -- SQL / TLS --> db
    api -- HTTPS --> email
```

| From | To | Protocol | Auth | Sync / async | Purpose |
| ---- | -- | -------- | ---- | ------------ | ------- |
| `web` | `api` | REST over HTTPS | Session cookie | Sync | All app data |

## Cross-cutting concerns

### Authentication and authorization

<!-- Sign-in methods, session/token strategy, roles and permissions, multi-tenancy. A sequence diagram is welcome. -->

### Secrets and configuration

<!-- Where secrets live per environment, how they reach each subcomponent. Names only, never values. -->

| Variable | Used by | Description |
| -------- | ------- | ----------- |
| `DATABASE_URL` | `api` | PostgreSQL connection string |

### Error handling, logging and monitoring

<!-- Log format, correlation IDs, error reporting, alerts. -->

### Environments

| Environment | Purpose | URL / target | Data |
| ----------- | ------- | ------------ | ---- |
| Local | Development | `localhost` | Seed data |
| Preview | One per PR | | Seed data |
| Staging | Pre-release checks | | Anonymized / seed |
| Production | Real users | | Real |

### Security and privacy

<!-- Transport security, data encryption at rest, personal data, compliance (e.g. GDPR), rate limiting, dependency scanning. -->

## Non-functional requirements

| Requirement | Target | How it's met |
| ----------- | ------ | ------------ |
| Expected users / traffic | | |
| Response time | | |
| Availability | | |
| Offline support | | |

## Decision records

<!-- One entry per significant choice. Never delete a decision; mark it as superseded and link the new one. -->

### DR-001: <Decision title>

- **Status:** Proposed / Accepted / Superseded by DR-XXX
- **Date:** YYYY-MM-DD
- **Context:** <!-- why a decision was needed -->
- **Options considered:**
  1. <!-- option A: pros / cons -->
  2. <!-- option B: pros / cons -->
- **Decision:** <!-- the choice -->
- **Consequences / trade-offs accepted:** <!-- what we give up, what it costs -->

## Growth path

| Trigger | Change |
| ------- | ------ |
| <!-- e.g. > 10k daily active users --> | <!-- e.g. add read replica, move background jobs to a queue --> |

## Assumptions

| Assumption | Impact if wrong |
| ---------- | --------------- |
| | |

## Open questions

| # | Question | Raised by | Status |
| - | -------- | --------- | ------ |
| 1 | | | Open / Answered |
