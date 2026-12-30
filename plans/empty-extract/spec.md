# Clear stale CSV rows after an empty extraction

Status: Approved and completed on 2026-12-30. See the [step record](./steps/01-empty-csv.md#record).

## Goal and exclusions

Make each CSV represent the current input to `write_csv`, including an empty list of rows.

Keep validation logic, retention settings, committed demo data and other output paths unchanged. Do not clean up past runs or contact live systems.

## Requirements

### R1. Make empty output independent of previous contents

- **Basis** — Inferred from fresh-file behavior in `gx_validations_extractor.py` and the warning in `GETTING_STARTED.md`. The maintainer can confirm replacement semantics.
- **Example** — A new nested path and a previously populated path both exist with exactly zero bytes after `write_csv(path, [])`. The adjacent file keeps its original bytes.
- **Acceptance** — Run `EmptyCsvTests.test_empty_paths` and `EmptyCsvTests.test_reused_path` on temporary files.

### R2. Keep populated output compatible

- **Basis** — Documented by the `write_csv` docstring and the field ordering in `gx_validations_extractor.py`.
- **Example** — After an empty write, rows `[{"a": 1}, {"b": 2}]` produce the header `a,b` followed by `1,` and `,2`.
- **Acceptance** — Run `EmptyCsvTests.test_repopulate` using a CSV reader and the existing Docker demo comparisons.

## Constraints and assumptions

Use Python 3 with PyYAML, Bash and Docker. Only the specific destination passed to the writer is replaceable. A skipped write is outside this contract.

## Domain challenge

**Suspicious result.** A new destination hides the stale data. Seed the target with real CSV bytes and check the entire file after the empty write. A missing file is also a failure. The second requirement covers the case that a narrow fix could miss.

## Delegated authority

After approval, the executor can edit the paths in [the step](./steps/01-empty-csv.md), run the checks and commit locally. Preserve the requirements, gate and existing assertions. Publication and changes to shared services are outside this plan.

## Acceptance and evidence

Protect the step gate, both acceptance checks and the existing Docker and context checks. Run the entire gate on the integrated result. Record the candidate revision, date, commands and outcomes in the step. Identify any unavailable or skipped check separately.

## Escalate when

Ask for a decision if retention rules require preserving old rows or the CSV schema needs to change, if a protected check cannot pass as written or if the work needs a wider scope.

## Exceptions and retirements

None. Retain all existing checks. Update the current guides when the behavior changes.
