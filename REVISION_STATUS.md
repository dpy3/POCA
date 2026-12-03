# POCA v0.2.5 release-candidate status

Updated: 2026-12-03
State: POCA v0.2.5 local release candidate; public tag not yet created. This candidate inherits the correction the supplied FSDC L/T/R L5 status to INDETERMINATE because no prespecified value decision rule is preserved in the accompanying materials; the verifier core and algorithm code are unchanged; backward-compatible batch JSON input/output was added in v0.2.4. No optimizer, experimental result, or verifier rule changed; only the supplied evidence classification was corrected. The selected reuse licence for author-generated records is CC BY 4.0; no separate data DOI is included in this package.

This tree is based on the public v0.2.1 release. The v0.2.1, v0.2.0, and v0.1.1 tags remain unchanged as earlier releases and baselines.

## Completed and checked

- The verifier specification, input schemas, and six hash vectors are present and parse; all six SHA-256 values were recalculated from normalized bytes.
- src/verify_evidence.py implements declared-artifact hash checks, result-row identifier association, campaign-wide run-ID coverage checks, wrapper-call reconciliation, and conversion to the existing POCA audit-record format. Its report preserves local and effective statuses.
- Missing parseable evidence is distinguished from observed mismatch: a missing results-file path and a results row with no run_id produce INDETERMINATE; a changed artifact hash and undeclared or duplicate campaign run IDs produce FAIL. A synchronized artifact-plus-manifest rewrite still passes declared consistency, as intended; the report states that this is not authentication or proof of execution provenance.
- The full local unit suite passed: 36 tests, including all 13 inherited evaluator tests.
- The pinned SciPy 1.16.2 smoke test passed on Python 3.13.7: logging-off/on outputs and RNG states matched; wrapper count and nfev were both 48. Local statuses were identity/budget/runnability PASS, path INDETERMINATE, and effective L3 BLOCKED_BY_UPSTREAM. This is one software-integration case, not a performance result or full candidate trace.
- The release manifest covers 70 files using text-lf-v1 or binary-exact-v1 hashes; byte-size values refer to the canonical bytes actually hashed. The manifest excludes itself.
- This status file records release checks before public tag. It does not claim that a public GitHub v0.2.5 tag or a fresh GitHub clone has been verified; those release checks remain pending.
- The companion manuscript candidate targets v0.2.5; the public tag and final PDF must be checked together before submission. No optimizer, result, or verification rule was changed in this patch.
- Highlights.txt has five manuscript-aligned statements, each within 85 characters.
- DATA_AVAILABILITY_REVIEW.md inventories the bundled data. The user selected CC BY 4.0 for author-generated data; no separate data repository or DOI has been created, and the final coauthor rights review remains pending.

## Release artifacts

- Verifier specification: spec/verify_v1.md and the three verifier JSON contracts in spec/.
- Implementation and tests: src/verify_evidence.py, src/test_verify_evidence.py.
- SciPy smoke adapter and protocol: src/run_scipy_smoke.py and validation/SCIPY_SMOKE_PROTOCOL_20261119.md.
- Canonical smoke output: validation/scipy_smoke_20261119/.
- Release manifest: RELEASE_MANIFEST.txt; earlier manifests are preserved for provenance.
- Clean-extraction verification is retained outside the package in the parent QA folder.

## Remaining gates

1. The authors must review the final code, manuscript claims, AI-assistance disclosure, author order, affiliations, funding, conflict statement, and CRediT roles.
2. Complete DATA_AVAILABILITY_REVIEW.md: confirm all coauthors approve CC BY 4.0 for the included author-generated records, check whether additional raw logs/configurations exist, and verify whether the selected journal requires a separate DOI-backed data record. Third-party source archives remain excluded.
3. Before submission, authors must confirm C1-C3, author metadata, data rights, and declarations against the public v0.2.5 tag; do not imply that a separate data DOI exists.
4. After publication, keep the GitHub release tag, manifest, README, software citation, and manuscript C1-C3 synchronized. Data records should be linked using the persistent identifier selected by the authors.

## Claim boundary

The verifier checks consistency among declared files, row identifiers, and calls visible at the objective wrapper. It does not authenticate the manifest, show that a declared source generated a result, prevent unlogged calls, verify optimizer correctness, or reconstruct candidate acceptance. For the tested SciPy interface, candidate path remains INDETERMINATE.

- Batch CLI smoke: the Verifier JSON array was evaluated into an array of reports; local VO remained NOT_TESTED, so L2-L5 were correctly BLOCKED_BY_UPSTREAM with VO as the minimal blocker.


- v0.2.4 synchronized the published figure masters and PDF exports with the manuscript. The v0.2.5 candidate increases Figure 2/4 text size and embeds searchable text; Figure 4 caption documents its log scale and 2-byte empty trace. No algorithm, verifier rule, or experimental record changed.
- VO interpretation is explicit: the runner-level paired logging comparison passed, but the manifest did not request the observer check; the audit record therefore retains VO=NOT_TESTED and the default graph blocks dependent claims.
