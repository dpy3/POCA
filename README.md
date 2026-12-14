# POCA: claim-dependency audit software

POCA helps a reviewer distinguish what a set of optimization records shows locally from what a stated prerequisite policy allows the reviewer to claim. For example, a matching call count can remain visible even when a missing observer check prevents a budget claim. POCA reports the blocking condition so the reviewer can request the missing evidence.

## Start with the archived example

Use Python 3 (reference interpreter: 3.13.7) from the repository root. The two commands below use only the standard library. Use a fresh working copy: the commands write three output files in the current directory.

```sh
python src/verify_evidence.py --manifest validation/scipy_smoke_20261119/manifest.json --report verify_report_reproduced.json --audit-records audit_records_reproduced.json
python src/audit_cli_v2.py audit_records_reproduced.json --output evaluated_records_reproduced.json
```

1. The **Verifier** checks declared artifact hashes, associates result rows by identifier and reconciles wrapper calls with reported counts. Read the full report for campaign checks, reasons and runs that could not be exported. The audit-record array alone is not a campaign verdict.
2. The **Evaluator** reads that same array and applies the prerequisite graph to each record. The Verifier also embeds a derived report for exportable records. Compare it with the standalone Evaluator output. A successful command exit means the command completed, not that the claims passed.

Expected output for the single archived record in `validation/scipy_smoke_20261119/`:

| Check | Local | Effective | Minimal blocker |
| --- | --- | --- | --- |
| L0 runnability, L1 declared source/result consistency | PASS | PASS | - |
| L2 budget | PASS | BLOCKED_BY_UPSTREAM | VO |
| L3 supplied evaluated-candidate path | INDETERMINATE | BLOCKED_BY_UPSTREAM | VO |
| L4 control, L5 incremental value | NOT_TESTED | BLOCKED_BY_UPSTREAM | VO |
| VO observer, VR replay | NOT_TESTED | NOT_TESTED | - |

The Verifier report status is `INDETERMINATE`; the Evaluator frontier is `["L1"]`. The 48 logged calls agree with `reported_fe` and the solver's `nfev`. The paired runs agreed on the compared outputs and RNG states, but the manifest did not request VO. The runner comparison does not set VO to PASS. L3 was requested but individual selection decisions were not recorded. Under the default graph, VO is a prerequisite for both L2 and L3. Blocking preserves the local observations; it does not refute them.

For a separate constructed example, run `python src/audit_cli_v2.py examples/branching_case.json`. L1 fails, L2 and L3 remain admissible, and L4 and L5 are blocked. This fixture is not the second stage of the archived example.

**Reading `minimal_blockers`.** The word “closest” in the legacy `src/audit_schema_v2.json` description is misleading. The implementation keeps nonpassing ancestors with no nonpassing ancestor of their own, not the nearest failing parent. For example, VO precedes L3, so only VO is listed for L4 in the archived example. If VO were resolved, L3 would still prevent L4 from passing. This is a policy implication, not a second run.

## Connect a different experiment

- **Artifact route.** Map a campaign to a v1 JSON manifest, CSV results and a JSONL call log. Declare artifact paths, roles, hash modes and hashes, map CSV columns, and link the run ID, result-row ID and call indices. Declare the budget policy and requested checks. See [the contract](spec/verify_v1.md) and [the example manifest](validation/scipy_smoke_20261119/manifest.json). `true_fe` in exported records denotes observed wrapper calls. Calls outside the wrapper cannot be ruled out. Changing an artifact and its declared hash together can preserve consistency.
- **Record route.** If local judgments are already available, supply a JSON object or array directly to the Evaluator. Use all 19 fields in [the record description](src/audit_schema_v2.json), including identifiers, run settings, counts and the eight local judgments. This route does not recheck artifacts. The CLIs implement their own input checks; the record description is not a general-purpose schema validator.
- **Policy.** To replace the default graph, embed `graph.nodes` (an ID-to-label object) and `graph.edges` (an array of `[predecessor, successor]` pairs) in the record. Keep all required flat fields. Supply statuses for new node IDs in `local_status`; entries there override mapped fields. The graph must be acyclic. `BLOCKED_BY_UPSTREAM` is derived, never a local input. The graph expresses prerequisites, not causal effects.

For compatibility, the graph labels `result_provenance` (L1, `identity`) and `evaluated_candidate_lineage` (L3, `path`) mean **declared source/result consistency** and **supplied evaluated-candidate path**. Neither label implies authentication or automatic path reconstruction. The v1 Verifier returns `INDETERMINATE` for requested path, observer or replay checks and `NOT_TESTED` for unrequested ones. It does not assess control comparability or incremental value.

## Tests and optional live integration

```sh
python -m unittest discover -s src -p "test_*.py" -v
```

The suite contains 36 unit tests in three modules: 23 Verifier, 11 current Evaluator and 2 legacy Evaluator tests. These are regression checks, not independent experiments.

Only the separate live SciPy example needs NumPy and SciPy. Use an isolated Python 3.13.7 environment and a new or empty output directory:

```sh
python -m pip install -r requirements-smoke.txt
python src/run_scipy_smoke.py --output-dir validation/scipy-smoke-local
python src/audit_cli_v2.py validation/scipy-smoke-local/audit_records.json --output validation/scipy-smoke-local/evaluated.json
```

This runs one logging-off/on pair on a three-dimensional sphere with seed 20261119. Compare the new `baseline_comparison.json`, counts and statuses with the archive. The archived environment records Python 3.13.7 and SciPy 1.16.2, not the NumPy version. The NumPy pin is for new runs only. This example is not an optimizer ranking or a test of general detection rates.

## Version, evidence and reuse

- [Maintenance scope](REVISION_STATUS.md) and [file hashes](RELEASE_MANIFEST.txt). The software baseline is [v0.2.5](https://github.com/dpy3/POCA/tree/v0.2.5); the [data archive](https://doi.org/10.5281/zenodo.25182627) identifies the original v0.2.5 evidence, not a new software release.
- Historical validation covers eight single-contract faults, 45 clean records (15 task-seed pairs under three logging modes), two external runnability failures and nine records from one corrected L-SHADE implementation through one author-written adapter. Nine records do not establish transfer across implementations. See [external origins](THIRD_PARTY_ORIGINS.md) before attempting the MATLAB studies: third-party archives are not bundled.
- To compare the three `workflow_example/` JSON outputs in the data archive with the repository example, normalize CRLF to LF. The archive's own checksums apply to its original bytes; do not rewrite the archived files.
- [Figure sources](source/README.md) document the archived illustrations and processed data. No ranking follows from a local pass.
- [MIT](LICENSE.txt) covers author-owned software and documentation. [CC BY 4.0](DATA_LICENSE.txt) covers author-generated research data and processed records, not third-party material.
