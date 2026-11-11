# API design: <Product name>

<!--
Template guidance (delete all HTML comments in the final document):
- This document is the human-readable companion to the machine-readable spec. Both are owned by the Software Architect and must always agree.
- Implementation agents implement and consume the API exactly as written here. Any change goes through an architecture update.
- Every operation traces to a feature or use case, and every field exists in the data model (or is explicitly derived).
- Every value in this template is an example.
-->

| Field | Value |
| ----- | ----- |
| Status | Draft / In review / Approved |
| Last updated | YYYY-MM-DD |
| API style | <!-- e.g. REST over HTTPS --> |
| Current version | `v1` |
| Spec file | <!-- e.g. `packages/api-spec/openapi.yaml` (OpenAPI 3.1) --> |
| Base URLs | <!-- per environment, e.g. local `http://localhost:8080/api/v1` --> |
| Data model | [data-model.md](data-model.md) |

## Summary

<!-- 2–4 sentences: who consumes the API, what style it uses, and anything unusual (e.g. real-time updates, device communication). -->

## Consumers

| Consumer | Interfaces used | Auth method |
| -------- | --------------- | ----------- |
| `web` | REST, WebSocket | Session cookie |
| `ios` | REST | Bearer token |

## Conventions

| Concern | Convention |
| ------- | ---------- |
| Versioning | URL prefix `/api/v1`; breaking changes only in a new version |
| Resource naming | Plural nouns, `kebab-case` (e.g. `/project-members`) |
| Field naming | `camelCase` in JSON |
| IDs | UUID v7, as strings |
| Dates and times | ISO 8601 / RFC 3339, UTC (e.g. `2026-10-28T10:00:00Z`) |
| Money | `{ "amount": 1250, "currency": "EUR" }` (minor units) |
| Pagination | Cursor-based: `?cursor=…&limit=50` (max 100); response has `nextCursor` |
| Filtering / sorting | `?status=active&sort=-createdAt` |
| Partial updates | `PATCH` with only the changed fields |
| Idempotency | `Idempotency-Key` header on `POST` operations that create or charge |
| Rate limits | <!-- e.g. 100 req/min per user; `429` with `Retry-After` --> |
| Content type | `application/json; charset=utf-8` |

## Authentication and authorization

<!-- How each consumer authenticates, token lifetime and refresh, and the role model. A sequence diagram is welcome. -->

```mermaid
sequenceDiagram
    participant C as Client
    participant A as API
    C->>A: POST /auth/sign-in
    A-->>C: 200 + session cookie
    C->>A: GET /projects (cookie)
    A-->>C: 200 projects
```

| Role | Description |
| ---- | ----------- |
| `member` | |
| `admin` | |

## Errors

All errors use <!-- e.g. RFC 9457 problem details (`application/problem+json`) -->:

```json
{
  "type": "https://example.com/errors/validation-failed",
  "title": "Validation failed",
  "status": 422,
  "code": "validation_failed",
  "detail": "The request body has invalid fields.",
  "errors": [{ "field": "name", "code": "required" }]
}
```

| Code | HTTP status | Meaning |
| ---- | ----------- | ------- |
| `unauthenticated` | 401 | Missing or invalid credentials |
| `forbidden` | 403 | Authenticated but not allowed |
| `not_found` | 404 | Resource doesn't exist or isn't visible to the caller |
| `validation_failed` | 422 | Request body or parameters are invalid |
| `conflict` | 409 | State conflict (e.g. duplicate) |
| `rate_limited` | 429 | Too many requests |

## Operation catalog

| Method | Path | Summary | Roles | Supports |
| ------ | ---- | ------- | ----- | -------- |
| `GET` | `/projects` | List projects | `member` | FEAT-0002, UC-0004 |
| `POST` | `/projects` | Create a project | `admin` | FEAT-0002, UC-0005 |

## Operations

<!-- Repeat for every operation in the catalog. Group by resource. -->

### Projects

#### `POST /projects`: Create a project

- **Purpose:** <!-- -->
- **Supports:** FEAT-0002, UC-0005
- **Auth / roles:** `admin`
- **Idempotent:** Yes, with `Idempotency-Key`
- **Reads:** `memberships`
- **Writes:** `projects`
- **Side effects:** <!-- e.g. sends `project.created` event, sends email -->

**Request body:**

| Field | Type | Required | Rules | Description |
| ----- | ---- | -------- | ----- | ----------- |
| `name` | string | Yes | 1–120 chars, trimmed | |

**Responses:**

| Status | Body | When |
| ------ | ---- | ---- |
| `201` | `Project` | Created |
| `403` | Error `forbidden` | Caller is not an admin |
| `422` | Error `validation_failed` | Invalid body |

**Example:**

```http
POST /api/v1/projects
Content-Type: application/json
Idempotency-Key: 7b1e…

{ "name": "Website relaunch" }
```

```json
{
  "id": "0192f0c4-…",
  "name": "Website relaunch",
  "createdAt": "2026-10-28T10:00:00Z"
}
```

## Shared schemas

<!-- Reusable objects referenced by operations. Each maps to the data model. -->

### `Project`

| Field | Type | Source (table.column) | Notes |
| ----- | ---- | --------------------- | ----- |
| `id` | string (uuid) | `projects.id` | |
| `name` | string | `projects.name` | |
| `createdAt` | string (date-time) | `projects.created_at` | |
| `memberCount` | integer | Derived: count of `memberships` | |

## Events and non-HTTP interfaces

<!-- WebSocket events, webhooks, MQTT topics, BLE characteristics. Delete if not applicable. -->

| Name / topic | Transport | Direction | Payload | Trigger | Supports |
| ------------ | --------- | --------- | ------- | ------- | -------- |
| `project.created` | WebSocket | Server → client | `Project` | After `POST /projects` | FEAT-0002 |
| `devices/{id}/telemetry` | MQTT (QoS 1) | Device → server | `Telemetry` | Every 60 s | FEAT-0007 |

## Code generation

<!-- Delete if not applicable. -->

| Output | Generator | Location | Consumed by |
| ------ | --------- | -------- | ----------- |
| TypeScript types + client | <!-- e.g. openapi-typescript --> | `packages/api-types` | `web` |

## Change policy

- The spec and this document are owned by the Software Architect. Implementation agents implement them exactly as written.
- Need a change? Flag it on your work item; a stakeholder assigns an architecture update.
- Additive changes (new optional fields, new operations) stay in the current version. Breaking changes need a new version or an approved deprecation plan.

## Changelog

| Date | Version | Change | Breaking |
| ---- | ------- | ------ | -------- |
| YYYY-MM-DD | v1 | Initial design | No |

## Assumptions

| Assumption | Impact if wrong |
| ---------- | --------------- |
| | |

## Open questions

| # | Question | Raised by | Status |
| - | -------- | --------- | ------ |
| 1 | | | Open / Answered |
