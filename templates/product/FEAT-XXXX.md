# {{feature_id}}: {{feature_name}}

<!--
Generation guidance (remove this comment in generated documents):
- A feature describes a product capability, its boundaries, and observable requirements.
	Document individual actor-to-system scenarios in linked use cases.
- Replace all {{placeholders}}. Use only supplied or verified product information.
	Write "Unknown" for missing facts and add a corresponding open question.
- Keep the numbered sections. For an inapplicable section, write
	"Not applicable: <reason>" instead of inventing content.
- Allocate a unique FEAT-XXXX identifier using the product's feature index;
	do not infer the next available number without checking existing identifiers.
- Save generated documents as docs/product/FEAT-XXXX.md and register them in
	the product's feature index. Use relative links to existing documents.
- Maintain the Related Use Cases section as the index of all use cases planned
	for this feature. Use the same UC-XXXX identifiers as their use-case documents.
- FR-001, AC-001, and other numbered row IDs are local to this document.
	Increment them for additional rows; qualify cross-document references
	with the feature ID (for example, FEAT-0001 / FR-001).
- Example row IDs are structural, not verified product facts. Do not fabricate
	related document IDs, links, approvals, implementation status, or targets.
- Specify observable behavior without prescribing implementation details unless
	an implementation constraint is explicitly required.
-->

## 1. Document Metadata

| Field | Value |
| --- | --- |
| Feature ID | {{feature_id}} |
| Product | {{product_name}} |
| Status | {{document_status}} |
| Owner | {{accountable_owner}} |
| Last updated | {{last_updated_yyyy_mm_dd}} |
| Source references | {{links_or_identifiable_sources_for_the_specification}} |

## 2. Problem and Intended Outcome

### Summary

{{concise_description_of_the_capability_and_the_value_it_provides}}

### Problem

{{who_has_the_problem_what_happens_today_and_why_it_matters}}

### Desired Outcomes

| ID | Outcome | Success measure | Target | Evidence source |
| --- | --- | --- | --- | --- |
| OUT-001 | {{user_or_business_outcome}} | {{metric_and_measurement_method}} | {{agreed_target_and_timeframe}} | {{supporting_source}} |

## 3. Scope

### In Scope

- {{included_capability_or_boundary}}

### Out of Scope

- {{explicit_exclusion_or_non_goal}}

## 4. Actors and Access

Actors may be people, external systems, devices, or automated processes.

| Actor or role | Goal or responsibility | Required permissions and boundaries |
| --- | --- | --- |
| {{actor_or_role}} | {{what_the_actor_needs_from_this_feature}} | {{allowed_actions_ownership_or_tenant_restrictions}} |

## 5. Functional Requirements

Each row defines one observable requirement. State conditions, expected behavior,
and relevant boundaries precisely enough to verify them.

| ID | Requirement | Rationale or source |
| --- | --- | --- |
| FR-001 | {{under_a_defined_condition_the_system_shall_produce_an_observable_result}} | {{why_required_or_source_reference}} |

## 6. Related Use Cases

List every use case planned for this feature, one row per unique UC-XXXX identifier.
Each row links to the UC-XXXX.md document describing that use case. Generated
feature and use-case documents share docs/product/, so use a filename-relative
link such as UC-0001.md. Replace the example row below with actual entries.

If a planned use case does not yet have a document, keep its row, write "Unknown"
in the Documentation cell, and track the missing specification as an open question.
If no use cases are planned, state that explicitly instead of retaining the example row.

| Use case ID | Documentation | Description | Requirements covered |
| --- | --- | --- | --- |
| {{use_case_id}} | [{{use_case_name}}]({{use_case_id}}.md) | {{actor_goal_or_short_description}} | {{functional_requirement_ids}} |

## 7. Acceptance Criteria

Cover the in-scope requirements, relevant business rules, quality constraints,
success paths, boundaries, and failure behavior. Use independently testable rows.

| ID | Requirement references | Given | When | Then |
| --- | --- | --- | --- | --- |
| AC-001 | {{requirement_ids_and_optional_use_case_flow_reference}} | {{initial_state_and_conditions}} | {{action_or_event}} | {{observable_result_and_state_changes}} |

## 8. Assumptions

Assumptions are unverified premises, not established requirements.

| ID | Assumption | Validation needed | Impact if false |
| --- | --- | --- | --- |
| ASM-001 | {{explicit_assumption}} | {{how_and_by_whom_to_validate}} | {{consequence}} |

## 9. Risks

| ID | Risk | Impact | Mitigation or decision needed |
| --- | --- | --- | --- |
| RISK-001 | {{risk_or_uncertainty}} | {{potential_effect}} | {{mitigation_or_required_decision}} |

## 10. Open Questions and Decisions

### Open Questions

| ID | Question | Affected sections or requirements | Owner | Resolution |
| --- | --- | --- | --- | --- |
| Q-001 | {{missing_fact_or_unresolved_question}} | {{affected_references}} | {{decision_owner}} | {{answer_or_unknown}} |

### Decisions

Record confirmed decisions only; put proposals in open questions.

| ID | Decision | Rationale and source | Date |
| --- | --- | --- | --- |
| DEC-001 | {{confirmed_decision}} | {{rationale_and_authoritative_source}} | {{decision_date_yyyy_mm_dd}} |
