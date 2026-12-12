# Assertion ownership

No existing assertion or test was retired. The [baseline](baseline.md) describes the full inventory and consuming gates. The copy change retains the same demo runner and comparisons. The configuration change does not change the fixture input or expected outputs.

| Existing owner and assertion | Invariant and input | Boundary and consuming gate | Retained owner and evidence |
| --- | --- | --- | --- |
| `tests/check_demo_weather.py::compare_outputs` file set, headers, row multisets, one run_date | All 12 synthetic demo CSVs preserve full output except timestamp values | End-to-end subprocess and filesystem; native demo and Docker `check` job | Same function and assertions. Candidate demo passes. Scratch changed-row input raises the expected mismatch. |
| `generator-tests/TESTS.md` valid and adversarial fixture descriptions | Six documented passing rows and six documented invalid rows | Manual generator fixture, distinct from demo integration | No assertion was removed. Passing fixture retains suite `pass_TEST_TABLE` and four `mostly` warnings. Combined adversarial run retains early malformed JSON failure. The remaining documented negative rows were not separately executed. |
| `tests/test_config_snapshot.py::ConfigSnapshotTests` | Explicit snapshot parse count, freshness, independent state, direct loading and invalid YAML | Lightweight stubbed stage prerequisite in the demo checker and manual unittest discovery | Same four cases run in both gates. Removing the deep copy fails the isolation case. |
| `tests/test_config_snapshot.py::run_demo_and_check_config` | Real stage wrappers use one explicit snapshot and direct and default loaders retain values | Same real demo child and Docker `check` job | Consumer forwarding mutation produces two explicit reads and fails the check. |
| `tests/test_plan_preflight.py` and `tests/test_secret_guard.py` | Graph, gate, secret rule, mode and redaction cases | Manual unittest discovery and separate workflow controls | Unchanged; baseline discovery passed 33 tests. |

The demo output comparison and the manual generator descriptions have different inputs, layers and observable effects. No equivalence was assumed. No release or deployment prerequisite was retired. Durable regressions for the new configuration behavior are recorded in [reuse](reuse.md).
