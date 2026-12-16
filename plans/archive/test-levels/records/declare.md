---
gist: "Read me when: you check how the test levels of this repository were declared and proved."
---

# Declare record

runner-commit: 866c80f162ca8697a345dbeb5933a33c8434e8ce
validator: ok
full-level: passed
ids: none
ids-reason: The suite runner `tests/check_demo_weather.py` prints no per-test lines and the script has no verbosity flag, so no IDs come from one log.
verdict: fresh
regression: none

## Notes

- Checked commit: `1110299` (tree `94268b407722`). The full check ran at that commit.
- `python3 -I <runner>/lib/levels.py validate test-levels.toml` printed `levels: ok`.
- `python3 -I <runner>/lib/checkpoint.py check . test-levels <scratch>/rt/test-levels <head> --level full` ended with `CHECK PASSED`. The Docker suite took 21.2 s, the whole level 21.8 s.
- `python3 -I <runner>/lib/evidence.py status . test-levels <scratch>/rt/test-levels` printed `verdict fresh`.
- `python3 tests/test_levels_parity.py` ran 8 tests, all passed.
- Regression level: none. The audit found no host-side command that passes without Docker.
- `scripts/test_docker.sh` is unchanged: the audit said `report-split: no`.
- The audit record stays `result: fail (ids not read)`. The gate accepts it with `ids: none`.
- `ci_only` holds the `secret_guard.py --range` command. It needs the pull request base and head, so it runs only in hosted CI.
- Skipped: hosted CI on the exact head. Risk: the workflow can differ at run time. Next check: the `context` workflow on the pull request.
