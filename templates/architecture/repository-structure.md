# Repository structure: <Product name>

<!--
Template guidance (delete all HTML comments in the final document):
- This is the map the bootstrap (Stage 5) follows exactly, and that CI/CD path filters rely on.
- Every value in this template is an example.
-->

| Field | Value |
| ----- | ----- |
| Status | Draft / In review / Approved |
| Last updated | YYYY-MM-DD |
| Monorepo tooling | <!-- e.g. pnpm workspaces + Turborepo, Cargo workspace, Nx --> |
| Architecture overview | [architecture-overview.md](architecture-overview.md) |

## Top-level layout

```text
.
├── apps/                 # Deployable subcomponents (one folder per subcomponent)
│   ├── api/
│   ├── web/
│   └── ios/
├── packages/             # Shared libraries used by more than one app
│   ├── api-spec/         # API specification (owned by the Architect)
│   ├── api-types/
│   └── design-tokens/
├── infra/                # Infrastructure as code, deployment config
├── docs/                 # Product, design and architecture docs
├── .github/workflows/    # CI/CD workflows
├── .editorconfig
├── .gitignore
└── README.md
```

| Path | Purpose | Owner |
| ---- | ------- | ----- |
| `apps/` | One folder per deployable subcomponent | Implementation agents |
| `packages/` | Shared code | Implementation agents |
| `infra/` | Infrastructure as code | |
| `docs/` | Documentation | PM / Design Lead / Architect |
| `apps/api/migrations/` | Database migrations | **Platform Engineer only** |
| `packages/api-spec/` | API specification (e.g. `openapi.yaml`) | **Software Architect only** |
| `.github/workflows/`, `.github/scripts/`, `deploy/`, `CODEOWNERS` | CI/CD and deployment | **Platform Engineer only** |

<!-- Paths owned only by the Software Architect or the Platform Engineer must also be listed in `CODEOWNERS`, so changes require stakeholder review. Implementation agents never edit them. -->

## Subcomponents

<!-- Repeat for every subcomponent in the architecture overview. -->

### `apps/api`: Backend API

**Tooling:** <!-- e.g. Cargo workspace, created with `cargo new` -->

```text
apps/api/
├── Cargo.toml            # Workspace manifest
├── crates/
│   ├── server/           # HTTP entry point, routing, middleware
│   ├── domain/           # Business logic, no I/O
│   └── persistence/      # Database access, migrations
├── migrations/
├── tests/                # Integration tests
├── .env.example
└── README.md
```

| Path | Purpose | May depend on |
| ---- | ------- | ------------- |
| `crates/server` | HTTP layer | `domain`, `persistence` |
| `crates/domain` | Business rules | nothing |
| `crates/persistence` | Data access | `domain` |

## Shared packages

| Package | Purpose | Consumed by | Published? |
| ------- | ------- | ----------- | ---------- |
| `packages/api-types` | Types generated from the API schema | `web` | No (workspace only) |

## Dependency rules

<!-- What may import what. A diagram is welcome. -->

```mermaid
flowchart TD
    web[apps/web] --> types[packages/api-types]
    web --> tokens[packages/design-tokens]
    api[apps/api]
```

- Apps never import from other apps.
- Packages never import from apps.

## Conventions

| Concern | Convention |
| ------- | ---------- |
| File / folder naming | <!-- e.g. kebab-case for TS, snake_case for Rust --> |
| Where tests live | <!-- e.g. next to the code (`*.test.ts`), `tests/` for integration --> |
| Environment variables | `.env.example` committed per subcomponent, `.env` git-ignored |
| Lint / format config | <!-- root config shared, per-app overrides allowed --> |
| Toolchain pinning | <!-- e.g. `rust-toolchain.toml`, `.nvmrc`, `.tool-versions` --> |
| Branch naming | <!-- e.g. `<issue-key>-short-description` --> |
| Commit messages | <!-- e.g. Conventional Commits --> |

## Standard scripts

Every subcomponent must expose these commands, so developers and CI run the same thing.

| Script | What it does | `api` | `web` | `ios` |
| ------ | ------------ | ----- | ----- | ----- |
| `dev` | Run locally with hot reload | `cargo run` | `pnpm dev` | Open in Xcode |
| `build` | Production build | `cargo build --release` | `pnpm build` | `xcodebuild …` |
| `test` | Run all tests | `cargo test` | `pnpm test` | `xcodebuild test …` |
| `lint` | Lint and format check | `cargo clippy && cargo fmt --check` | `pnpm lint` | `swiftlint` |

## Local development prerequisites

| Tool | Version | Needed for |
| ---- | ------- | ---------- |
| | | |

## Assumptions

| Assumption | Impact if wrong |
| ---------- | --------------- |
| | |

## Open questions

| # | Question | Raised by | Status |
| - | -------- | --------- | ------ |
| 1 | | | Open / Answered |
