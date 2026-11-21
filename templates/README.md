# Document templates

Project-agnostic templates the agents use to write each product's documentation. They live here, not in product repositories, so every product starts from the same version.

Agents check this repository out (`multica repo checkout https://github.com/pqpvc/agents.git`) to read them and write the finished documents into the product's repository. Each agent's `# Templates` section lists the templates it uses and where the finished document goes.

| Folder | Used by | Templates |
|---|---|---|
| `product/` | Product Manager | `feature-index.md`, `FEAT-XXXX.md`, `UC-XXXX.md` |
| `design/` | Design Lead | `design-guidelines.md` |
| `architecture/` | Software Architect (the Platform Engineer records as-built facts) | `architecture-overview.md`, `data-model.md`, `ci-cd.md`, `repository-structure.md`, `api-design.md` |
| `implementation/` | Implementation Coordinator | `implementation-plan.md` |

Changing a template only affects documents written after the change; existing product documents are not updated automatically.
