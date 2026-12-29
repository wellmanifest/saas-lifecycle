# Ticket 019: Add read-only DockURI catalog manifest and live invocation tests for wellmanifest/saas-lifecycle

- **ID**: ticket-019
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: VALIDATION
- **Created**: 2026-12-29

## Goal and scope

Add `standard/dockuri.json` (`wellmanifest.dockuri/manifest/v1`,
`catalog_only_no_execution_grant`, `grants_execution_authority: false`)
declaring 6 pure/read-only `wellmanifest/saas-lifecycle` operations plus
zero-skip conformance and 6/6 live invocation tests in
`standard/test_dockuri_manifest.py` (Atlas r6.52 Contract-Configuration / P3).

## Acceptance criteria

- [x] AC-01: `standard/dockuri.json` declares 6 unique closed pure/read-only operations with `grants_execution_authority: false`.
- [x] AC-02: `standard/test_dockuri_manifest.py` verifies strict JSON, secret-freedom, signature parity, and invokes all 6/6 operations live.
- [x] AC-03: `ruff check`, `standard/conformance.py --all`, and `./project/governance-check.sh` pass cleanly.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
