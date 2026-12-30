---
id: 01-empty-csv
status: done
depends_on: []
touches:
  - gx_validations_extractor.py
  - tests/test_empty_csv.py
  - tests/check_demo_weather.py
  - README.md
  - GETTING_STARTED.md
  - RELEASE_NOTES.md
lane: none
requirements: [R1, R2]
gate: PYTHONPATH=tests python3 -m unittest -v test_empty_csv.EmptyCsvTests.test_empty_paths test_empty_csv.EmptyCsvTests.test_reused_path test_empty_csv.EmptyCsvTests.test_repopulate && bash scripts/test_docker.sh
claimed_by: "Codex"
claimed_at: "2026-12-30T16:35:53Z"
evidence: "2026-12-30 at 0e6acf13bdb15466c10fef21df23d2ed3cba6296: PYTHONPATH=tests python3 -m unittest -v test_empty_csv.EmptyCsvTests.test_empty_paths test_empty_csv.EmptyCsvTests.test_reused_path test_empty_csv.EmptyCsvTests.test_repopulate && bash scripts/test_docker.sh passed. All 3 named tests, 7 Docker tests and 12 sample CSV comparisons passed."
---

# Clear stale CSV rows after an empty extraction

## Change

- In the new test module, use temporary directories. Implement the three cases in the spec. Check that the first populated write has content. Capture the reused-path failure before the fix.
- Add the new test class to the existing suite in `tests/check_demo_weather.py`. Keep the config tests, subprocess checks and output comparisons intact. Use the existing import pattern so that both entry points work.
- Replace the empty branch’s touch operation with a zero-byte write. Keep directory creation and populated serialization intact.
- Correct the warnings in both guides. Add the next release note and use its version prefix in the implementation commit. Stage the test module before Docker builds its tracked-file snapshot.

## Do not change

Keep validation logic, retention settings, committed demo data and other output paths unchanged. Do not clean up past runs or contact live systems. Preserve the gate and stay within the declared paths.

## Already done by earlier steps

None. This is the only step.

## Done when

All three named tests run and pass. The Docker suite includes the new cases and still runs the config tests, pipeline and all sample comparisons.

## Record

On 2026-12-30, the three named tests ran against the writer at `691de2d`.
Only `test_reused_path` failed. The file still contained `b'a\r\n1\r\n'`
after the empty write. The new path and repopulation tests passed.

The full gate passed on 2026-12-30 at `0e6acf13bdb15466c10fef21df23d2ed3cba6296`.
Docker ran the context checks, four config tests, three CSV tests and the
demo pipeline. The native run with `python tests/check_demo_weather.py` also
passed. Both runs verified the stage config reads and direct loads and matched
all 12 sample CSVs. No checks were skipped or unavailable.

## Resume notes

None.
