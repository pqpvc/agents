# Data model: <Product name>

<!--
Template guidance (delete all HTML comments in the final document):
- Every entity must trace back to at least one feature or use case. No speculative entities.
- Types are logical/database types for the chosen database (see the architecture overview).
- Every value in this template is an example.
-->

| Field | Value |
| ----- | ----- |
| Status | Draft / In review / Approved |
| Last updated | YYYY-MM-DD |
| Database | <!-- e.g. PostgreSQL 17 --> |
| Architecture overview | [architecture-overview.md](architecture-overview.md) |

## Summary

<!-- 2–4 sentences: the core entities and how the data is organized (e.g. "multi-tenant by organization; every business record belongs to one organization"). -->

## Conventions

| Concern | Convention |
| ------- | ---------- |
| Table names | `snake_case`, plural (e.g. `users`) |
| Column names | `snake_case` |
| Primary keys | `id`, UUID v7 |
| Foreign keys | `<entity>_id` |
| Timestamps | `created_at`, `updated_at`, UTC, `timestamptz` |
| Deletion | Soft delete with `deleted_at`, unless stated otherwise |
| Money | Integer minor units + ISO 4217 currency code |
| Enums | <!-- e.g. database enum types, or text with check constraint --> |

## Entity relationship diagram

```mermaid
erDiagram
    ORGANIZATION ||--o{ MEMBERSHIP : has
    USER ||--o{ MEMBERSHIP : has
    ORGANIZATION ||--o{ PROJECT : owns

    ORGANIZATION {
        uuid id PK
        text name
        timestamptz created_at
    }
    USER {
        uuid id PK
        text email UK
        timestamptz created_at
    }
    MEMBERSHIP {
        uuid id PK
        uuid organization_id FK
        uuid user_id FK
        text role
    }
    PROJECT {
        uuid id PK
        uuid organization_id FK
        text name
    }
```

## Entities

<!-- Repeat for every entity in the diagram. -->

### `users`

**Purpose:** <!-- what this entity represents -->

**Supports:** <!-- e.g. FEAT-0001, UC-0003 -->

**Owner / access scope:** <!-- who owns the record, who can read/write it -->

| Field | Type | Nullable | Default | Constraints | Description |
| ----- | ---- | -------- | ------- | ----------- | ----------- |
| `id` | `uuid` | No | generated | PK | |
| `email` | `text` | No | | Unique, lowercase | Sign-in email |
| `created_at` | `timestamptz` | No | `now()` | | |
| `updated_at` | `timestamptz` | No | `now()` | | |
| `deleted_at` | `timestamptz` | Yes | `null` | | Soft delete marker |

**Indexes:**

| Name | Fields | Type | Reason |
| ---- | ------ | ---- | ------ |
| `users_email_key` | `email` | Unique | Sign-in lookup |

**Personal data:** <!-- which fields are personal data, and how they are handled on account deletion -->

## Multi-tenancy and access rules

<!-- How data is isolated between tenants (e.g. organization_id on every row + row-level security), and how each role can access each entity. -->

| Entity | Owner | Read | Create / update | Delete |
| ------ | ----- | ---- | --------------- | ------ |
| `projects` | Organization | Members | Admins | Admins |

## Data lifecycle

| Entity | Created when | Deleted how | Retention | Audit trail |
| ------ | ------------ | ----------- | --------- | ----------- |
| `users` | Sign-up | Soft delete, hard delete after 30 days | | Yes / No |

## Feature traceability

| Feature / use case | Entities |
| ------------------ | -------- |
| FEAT-0001 | `users`, `memberships` |

## Data volume and growth

| Entity | Expected rows (year 1) | Growth driver | Notes |
| ------ | ---------------------- | ------------- | ----- |
| | | | |

## Migrations and seed data

<!-- The Software Architect designs the schema in this document; the Platform Engineer implements it with migrations, exactly as documented. Implementation agents and engineers use the existing tables and never change the schema. -->

- **Owner:** Software Architect (design, this document) · Platform Engineer (migrations)
- **Migration tool:** <!-- e.g. SQLx migrations, Prisma Migrate -->
- **Location:** <!-- e.g. apps/api/migrations -->
- **Naming:** <!-- e.g. `YYYYMMDDHHMMSS_short_description.sql` -->
- **Rules:** merged migrations are never edited; every change is a new migration. <!-- add e.g. reversible where possible, expand/contract for breaking changes, no destructive change without a two-step deploy -->

| Migration | Description | Related change |
| --------- | ----------- | -------------- |
| `0001_initial` | Initial schema | Kickoff |

- **How to request a schema change:** flag it on your work item; a stakeholder assigns an architecture update to the Software Architect, who updates this document and hands the migrations to the Platform Engineer.
- **Seed data:** <!-- what local and preview environments get seeded with -->

## Assumptions

| Assumption | Impact if wrong |
| ---------- | --------------- |
| | |

## Open questions

| # | Question | Raised by | Status |
| - | -------- | --------- | ------ |
| 1 | | | Open / Answered |
