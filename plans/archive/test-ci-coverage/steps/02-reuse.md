---
id: 02-reuse
status: done
depends_on: [01-baseline]
touches:
  - "plans/test-ci-coverage/records/assertions.md"
  - "plans/test-ci-coverage/records/reuse.md"
  - "configs/demo_weather.yaml"
  - "gx_generator.py"
  - "gx_consumer.py"
  - "end_to_end.py"
  - "common.py"
  - "gx_validations_extractor.py"
  - "clear_old_gx_validations.py"
  - "generator-tests/TESTS.md"
  - "tests/check_demo_weather.py"
  - "tests/test_config_snapshot.py"
lane: none
gate: "test -s plans/test-ci-coverage/records/assertions.md && test -s plans/test-ci-coverage/records/reuse.md && python3 scripts/plan_preflight.py --all"
requirements: [R2]
evidence: "Run-local explicit YAML reads and parses reduced 5 to 1, default imports and stage config isolation retained; demo ignores only local .venv; full native 12 CSVs and the passing generator fixture and early malformed-JSON failure match baseline, scratch freshness/isolation and negative controls verified. See records/reuse.md and records/assertions.md."
---

# Reuse metadata and consolidate equivalent assertions

Use the baseline counts to pick the highest-cost repeat. Confirm the need and trace the callers and data. Try existing code first, then the platform or standard library, then an installed dependency, then small new code. A single file read and validated parse per full-run snapshot is the default for common YAML, TOML, JSON, Markdown front matter and fixture metadata. With separate processes, load once per process unless an existing explicit immutable artifact can be shared safely. Give tests separate mutable state, databases, files and environments. For any longer-lived cache, prove correct refresh on file replacement, content or validation changes, and missing-file and tamper cases. Use representative call-count and isolation tests.

Record each duplicate group in `records/assertions.md`. Columns are old test ID and assertion, invariant or requirement IDs, fixture and boundary, retained test ID, every consuming gate, and verification evidence. Cite every retained assertion from the affected requirements or gate inventory. Compare positives and negatives. Use one owning test or shared setup only when the outcome and tested boundary match. A common prerequisite runs on the candidate before its dependent suites. A skipped, missing or failed prerequisite stops the full gate.

Keep generator unit outcomes, GX validation and extraction, demo outputs, invalid-config cases and container smoke. Compare expected suite IDs and warnings and run the existing Docker flow with the pinned dependencies.

Record timings and the reason for any no-change decision. Use fixed scratch mutations to prove that removing or breaking the retained high-value assertions that cover removed work still fails for the intended reason. Preserve the pipeline contract and measure the whole gate again. Limit workflow implementation to routing changes that keep that contract and record a scoped amendment first if the current step paths do not include it.

The baseline traced five reads of the explicit config. The shared loader, extractor and cleanup paths are in scope so the orchestrator can pass one parsed input to all five stages. Keep each stage CONFIG independent and keep standalone loads and import defaults intact. An explicit pipeline invocation reads the supplied file again. The demo copy may exclude the local `.venv` because the child runs with the caller’s interpreter.

Retain the snapshot regression cases from review in one lightweight unittest module. The existing demo checker runs those cases before its original CLI subprocess and output comparison. Manual unittest discovery uses the same tests. The workflow and Docker command remain intact.
