# Converted Roles Live Run

This record documents one live run of the converted roles against the
configured live model service. The run was made from this repository on
2026-12-22T21:19:51Z with `tests/e2e/run_converted_roles_live.py`, which drives
every converted role through its real engine entry with native tool calling
offered and records every model reply. The harness reported every role as
reached and no problem.

For each role the table names the structured decision call observed and states
that no tool-call markup answer and no fixed-JSON answer appeared. The live run
also observed no unstructured text reply and no use of the textual path while
native tools were available.

| Role | Structured call observed | Other structured calls observed | Result reached | Tool-call markup or fixed-JSON answer |
|------|---------------------------|--------------------------------|----------------|---------------------------------------|
| Release auditor | `submit_audit` | `context_page` | Audit verdict recorded from the call | None |
| Task reviewer | `pass` | `list_files`, `read_file` | Review verdict recorded from the call | None |
| Release train | `report_findings` | — | Findings returned from the call | None |
| Prerelease | `propose_replacements` | — | Internal versions replaced from the call | None |
| Adoption | `choose_paths` | — | Control and e2e folders chosen from the call | None |
| Repository-initialisation | `done` | `list_files`, `read_file`, `write_file`, `run` | Test gate reported from the call | None |
| Dependency | `report_dependencies` | `list_files`, `read_file` | Dependency report returned from the call | None |
| Watchdog judge | `verdict` | `process_state` | Liveness verdict returned from the call | None |
| Selection agent | `select` | — | Candidate and criterion recorded from the call | None |
| Quality check | `agree` | — | Gate decision recorded from the call | None |
| Completeness decision | `agree` | `context_page` | Gate decision recorded from the call | None |
