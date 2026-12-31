# Diagit NO_LICENSE qualification (DIAGIT-META-002)

Read-only qualification of the Diagit finding for `wellmanifest/saas-lifecycle`
under native ticket `ticket-023` (PLF-31394, admitted from GitHub issue
`wellmanifest/saas-lifecycle#27`). This document records the qualification
outcome only. It does not grant, change or waive repository licensing.

## Finding under review

| Field | Value |
| --- | --- |
| Repository | `wellmanifest/saas-lifecycle` |
| Diagnostic | `DIAGIT-META-002` |
| Code | `NO_LICENSE` |
| Category / class | `repository-metadata` / `policy` |
| Severity | `SEVERITY_INFO` |
| Fingerprint | `2568e5c6773b6e1a7a27fd2baf39b22edc74d48f481f1a9a42f785203ecb045f` |
| Issue | `wellmanifest/saas-lifecycle#27` (PLF-31394) |
| Ticket / workstream | `ticket-023` / `integration` |
| Qualification base | `cd3fb9103a133ce43dceece84b4319fe5d797e18` (`main`) |
| Issue-observed HEAD | `82f1e8cdda1df78c9de2ef02b1cf14425eded439` |
| Repository version | `0.1.0-dev` (`VERSION`, unchanged) |

## Observation reproduced at the frozen base

The finding is factually accurate on the frozen base: the repository has no
root license file.

Evidence (read-only, run inside the ticket checkout):

```
$ git rev-parse HEAD
cd3fb9103a133ce43dceece84b4319fe5d797e18
$ ls -la LICENSE* COPYING* NOTICE* 2>/dev/null
# no output; no such root file
$ git ls-files | grep -iE 'licen|copying|notice|legal'
# no output; no tracked license artifact in any directory
$ git log --all --oneline -- 'LICENSE*' 'COPYING*'
# no output; no license file exists in reachable history
```

Version semantics: the repository version is `0.1.0-dev` and is untouched by
this qualification. No dependency manifest, git dependency reference or PyPI
distribution metadata was changed, because this ticket is not a distribution
change. The issue-observed HEAD and the frozen base are different revisions,
but both expose the same absence; the finding is therefore reproducible and
not a stale-HEAD artifact.

## Owner-profile reconciliation

Licensing is an owner/legal decision, not an automatic repository repair:

- `docs/ARCHITECTURE.md` assigns license text and policy ownership to
  `wellmanifest/legal-lifecycle`; this repository explicitly does not define
  license text.
- `.governance/manifest.json` and `.governance/standard-adoption.json` describe
  an experimental standards repository (`mode: audit`, `profile: baseline`,
  `repositoryRole: unclassified`) and contain no managed license profile.
- No protected owner-profile license decision is recorded in this repository
  that would authorize minting a root `LICENSE` file here.

Per the acceptance criteria, the absence is reconciled with the existing owner
profile by leaving licensing to the owner/legal authority. No `LICENSE`,
`COPYING` or `NOTICE` file was created or modified, and no license identifier
was introduced into package metadata.

## CI status (local and protected OneDev)

- Repository-local OneDev configuration: absent. There is no
  `.onedev-buildspec.yml`/`.onedev-buildspec.yaml` and no
  `.governance/local-ci-publication.json`; the adopted default is protected
  local OneDev verification. Missing profile files are a coverage gap, never
  evidence of successful local CI.
- The OneDev service is reachable at `http://localhost:6610/` (HTTP 200) from
  the workspace, but its API requires authentication. This read-only ticket
  deliberately did not read or present credentials, so no authenticated build
  receipt was obtained here.
- Hosted CI is declared by `.github/workflows/lifecycle-conformance.yml` with
  required check `standards / lifecycle conformance`
  (`.governance/required-checks.json`). Hosted workflow presence does not prove
  a successful run and does not replace protected OneDev observation.
- The trusted publication runner owns the authoritative OneDev head/base
  observation and independent Validator invocation outside this repository
  checkout.

## Qualification outcome

**CONFIRMED OBSERVATION — NO CHANGE.**

- Not a false positive: the root license absence is real and reproducible.
- Not a defect remediation for this workstream: adding a license is an
  owner/legal decision, so no material repository change is made.
- Disposition: no-change; licensing remains with the owner/legal profile
  (`wellmanifest/legal-lifecycle`). The finding should be retained as an
  informational owner decision, not re-raised as an automatic code fix.
- Native linkage: this is the native ticket (`ticket-023`, PLF-31394, issue
  #27) in the `integration` workstream. No additional native ticket is
  required for a no-change outcome.

## Rollback

Revert the commit that adds `docs/DIAGIT_NO_LICENSE_QUALIFICATION.md`. No other
file is part of the material change.
