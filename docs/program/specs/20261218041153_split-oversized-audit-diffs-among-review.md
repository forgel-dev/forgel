# Task Spec: Split oversized audit diffs among reviewer subagents and re-verify findings

## Document Information

| Field | Value |
|-------|-------|
| Feature | Split oversized audit diffs among reviewer subagents and re-verify findings |
| Project | — |
| Task | `20261218041153_split-oversized-audit-diffs-among-review` |
| Plan | `20261218040405_split-oversized-audit-diffs-among-review` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T04:11:53+00:00 |
| Source | Plan `20261218040405_split-oversized-audit-diffs-among-review` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release auditor measures the diff against the model's context limit and audits it directly in a paged window when it fits; otherwise it splits the diff into chunks with stated scopes, hands each chunk to a reviewer subagent with the same task and rules limited to that chunk (chunks may overlap, no once-only rule), aggregates the subagents' findings and re-verifies each concrete finding against the full diff through paged context before returning the audit result, treating subagent output as evidence and not a verdict, while preserving the existing audit prompt rules and audit result format.

**Outcome:** The owner decides this task's scope before it can be implemented.

## Product Intent

—

## User Experience

—

## Roadmap

—

## Goals

- None stated.

## Non-Goals

- None stated.

## User Decisions

| — | No explicit user decisions were recorded in this conversation. | — |

## Functional Requirements

- None stated.

## User Stories

- None stated.

## Acceptance Criteria

- None stated.

## Work Packages

- None stated.

## End-to-end Scope

—

## Scope Boundaries

- None stated.

## Risks

- the requirements writer failed on model call 2: model request failed after 1 attempt(s): HTTP 400; research: read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py, read_file:src/forgel/release_audit.py

## Open Questions

- None.

## Assumptions

- None stated.

## Related Documents

- `docs/program/decisions.md`

## Revision History

- 1.0.0 — blocked: the specification needs a decision
