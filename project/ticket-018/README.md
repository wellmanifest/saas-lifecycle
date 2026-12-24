# Ticket 018: Upgrade dsl-manifest schema pin to c9b44856 and set decisionProtocol none

- **ID**: ticket-018
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-24

## Goal and scope

Addresses `wellmanifest/saas-lifecycle/manifest-migration-01` from
`Scope-Ecosystem-r6.0-full` (`REGRESSION_ON_UPGRADE` between pinned
`wellmanifest/dsl@b7d0595c` and current `wellmanifest/dsl@c9b44856` requiring
`$.llm.decisionProtocol`).

Updates both `$schema` (to immutable `c9b44856168e80a0738342d0551c0f2ff64012c2`)
and `$.llm.decisionProtocol: "none"` atomically so `dsl-manifest.json` stays
valid against its declared pinned schema without breaking historical pins.

## Acceptance criteria

- [x] AC-01: `$schema` pins `wellmanifest/dsl@c9b44856168e80a0738342d0551c0f2ff64012c2` and `$.llm.decisionProtocol` is `"none"`.
- [x] AC-02: `wellmanifest/dsl/src/dsl_check.py validate --root . dsl-manifest.json`, `standard/conformance.py --all`, and `./project/governance-check.sh --actor agent` pass.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
