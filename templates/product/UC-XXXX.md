# {{use_case_id}}: {{use_case_name}}

<!--
Generation guidance (remove this comment in generated documents):
- A use case describes one actor goal and the interactions needed to achieve it,
  including meaningful alternatives and failures. It is not a feature inventory
  or a technical implementation plan.
- Replace all {{placeholders}}. Use only supplied or verified product information.
  Write "Unknown" for missing facts and add a corresponding open question.
- Keep the numbered sections. For an inapplicable section, write
  "Not applicable: <reason>" instead of inventing content.
- Allocate a unique UC-XXXX identifier after checking existing use-case identifiers.
  Save generated documents as docs/product/UC-XXXX.md.
- Link existing feature documents with relative links, and register this use case
  in each related feature's Related Use Cases section.
- Step numbers, ALT-001, EXC-001, and AC-001 are local to this document.
  Increment IDs for additional flows or rows; qualify cross-document references
  with the use-case ID (for example, UC-0001 / ALT-001).
- Example flow and row IDs are structural, not verified product facts. Do not
  fabricate related document IDs, links, approvals, or implementation status.
- Describe observable interactions at the product boundary. Do not assume a UI,
  a human actor, or a particular implementation unless the sources require one.
-->

## 1. Document Metadata

| Field | Value |
| --- | --- |
| Use case ID | {{use_case_id}} |
| Feature | {{feature_id_with_link_to_feature_documentation}} |
| Status | {{document_status}} |
| Owner | {{accountable_owner}} |
| Last updated | {{last_updated_yyyy_mm_dd}} |

## 2. Goal and Context

| Field | Description |
| --- | --- |
| Goal | {{single_outcome_the_primary_actor_wants_to_achieve}} |
| System boundary | {{product_or_subsystem_responsible_for_the_behavior}} |
| Primary actor | {{person_external_system_device_or_process_initiating_the_goal}} |
| Supporting actors | {{other_actors_or_external_systems_and_their_responsibilities}} |
| Stakeholder interests | {{relevant_stakeholders_and_the_outcomes_they_need_protected}} |
| Trigger | {{event_that_starts_the_use_case}} |

## 3. Preconditions

Preconditions must already hold before the trigger. If this use case performs a
check, describe that check and its failure path in the flows instead of assuming
it has succeeded.

- {{required_initial_state_or_prior_event}}
- {{required_actor_identity_access_or_resource_availability}}

## 4. Postconditions

### Success Guarantee

- {{observable_end_state_when_the_goal_is_achieved}}
- {{data_changes_outputs_or_external_effects_that_must_have_occurred}}

### Minimum Guarantee

State what remains true even if the goal is not achieved, including data
integrity, partial effects, and any required cleanup or audit evidence.

- {{invariant_or_preserved_state_on_unsuccessful_completion}}

## 5. Main Success Flow

Describe one ordered path from the trigger to the success guarantee. Keep steps
atomic and identify who acts. Include observable system responses, validations,
and state changes without prescribing screens or internal components.

| Step | Acting party | Action or observable response |
| --- | --- | --- |
| 1 | {{primary_actor_or_system}} | {{initiating_action_or_trigger_handling}} |
| 2 | {{system_or_supporting_actor}} | {{next_response_validation_or_state_change}} |
| 3 | {{primary_actor_or_system}} | {{action_or_response_that_completes_the_goal}} |

## 6. Alternative Flows

Repeat the following block for each valid variation. Name the exact branch point
and whether the flow rejoins a specific step or ends with a stated outcome.

### ALT-001: {{alternative_name}}

| Field | Description |
| --- | --- |
| Branch point | {{main_flow_step_or_other_flow_id_and_step}} |
| Condition | {{condition_selecting_this_path}} |

1. {{actor_or_system_action}}
2. {{observable_response_and_state_change}}

**Continuation:** {{resume_at_exact_flow_and_step_or_end_with_named_outcome}}

**Postconditions:** {{resulting_state_and_whether_the_success_guarantee_holds}}

## 7. Exceptions and Recovery

Repeat the following block for each relevant failure. Consider rejected input,
access denial, dependency failures, cancellation, retries, or concurrent changes
only where applicable. Do not assume retry or rollback behavior without evidence.

### EXC-001: {{exception_name}}

| Field | Description |
| --- | --- |
| Failure point | {{main_or_alternative_flow_id_and_step}} |
| Condition | {{error_or_interruption_condition}} |

1. {{how_the_system_reports_or_exposes_the_failure}}
2. {{recovery_or_termination_actions_and_any_partial_effects}}

**Continuation:** {{resume_at_exact_flow_and_step_or_end_with_named_failure_outcome}}

**Postconditions:** {{resulting_state_and_how_the_minimum_guarantee_is_preserved}}

## 8. Scenario Data and Constraints

### Inputs and Outputs

| Data | Direction | Required constraints | Source or destination |
| --- | --- | --- | --- |
| {{data_item}} | {{input_or_output}} | {{required_fields_valid_ranges_format_or_sensitivity}} | {{actor_or_system}} |

### Scenario-Specific Constraints

Reference feature-level constraints where possible. Capture additional timing,
access, privacy, accessibility, or channel constraints only when this scenario
requires them.

| Constraint or reference | Affected flow and step | Verification method |
| --- | --- | --- |
| {{constraint_or_feature_qualified_quality_requirement_reference}} | {{flow_and_step_reference}} | {{observable_check_and_required_conditions}} |

## 9. Acceptance Scenarios

Cover the main flow, each documented alternative and exception, and relevant
boundaries. Expected results must include final state and external effects,
not just a success or error message.

| ID | Flow and requirement references | Given | When | Then |
| --- | --- | --- | --- | --- |
| AC-001 | {{flow_and_feature_qualified_requirement_references}} | {{preconditions_and_scenario_data}} | {{actor_action_or_event}} | {{observable_outcome_and_postconditions}} |

## 10. Assumptions and Open Questions

### Assumptions

| ID | Assumption | Validation needed | Impact if false |
| --- | --- | --- | --- |
| ASM-001 | {{unverified_premise}} | {{how_and_by_whom_to_validate}} | {{affected_flow_or_guarantee}} |

### Open Questions

| ID | Question | Affected flow or requirement | Owner | Resolution |
| --- | --- | --- | --- | --- |
| Q-001 | {{missing_fact_conflict_or_unresolved_behavior}} | {{affected_references}} | {{decision_owner}} | {{answer_or_unknown}} |