# Audit record

base-commit: ca1e07e13f0c8cb89a27ff4e31bdaee2feb44fd4
python-version: 3.12.3
suite-command: bash scripts/test_docker.sh
id-format: unittest-verbose
runs: 3
ci-command: context.yml: python3 scripts/check_context.py
ci-command: context.yml: python3 scripts/secret_guard.py --tracked
ci-command: context.yml: python3 scripts/secret_guard.py --range "$BASE_SHA..$HEAD_SHA"
ci-command: context.yml: python3 scripts/plan_preflight.py --all
ci-command: context.yml: bash scripts/test_docker.sh
run-1-seconds: 19.5
run-1-exit: 0
run-1-ids: none
run-1-id-hash: none
run-2-seconds: 10.3
run-2-exit: 0
run-2-ids: none
run-2-id-hash: none
run-3-seconds: 10.1
run-3-exit: 0
run-3-ids: none
run-3-id-hash: none
report-split: no
collect-refused: error: <scratch>/run/run1.log: no test
collect-refused: error: <scratch>/run/run2.log: no test
collect-refused: error: <scratch>/run/run3.log: no test
median-seconds: 10.3
ids-equal: unknown
result: fail (ids not read)

## Notes

- Tests that hosted CI does not run: none. CI runs `bash scripts/test_docker.sh`, which runs `tests/check_demo_weather.py` in Docker.
- No test IDs were read. `tests/check_demo_weather.py` uses its own runner and prints no per-test lines. `f02-declare` declares `ids: none`.
- Commands that could not run on the host: `python3 tests/check_demo_weather.py` exits 1. The host Python has no `great_expectations`, so `tests/test_config_snapshot.py` fails with `ModuleNotFoundError`. The first four unit tests pass.
- Host-side command without Docker: none that passes. No time to report.
- The Docker daemon ran. The audit made three runs, all with exit 0.
