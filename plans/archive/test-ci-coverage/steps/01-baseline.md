---
id: 01-baseline
status: done
depends_on: []
touches:
  - "plans/test-ci-coverage/records/baseline.md"
lane: none
gate: "test -s plans/test-ci-coverage/records/baseline.md && python3 scripts/plan_preflight.py --all"
requirements: [R1]
evidence: "Exact main 8a0781f, three native and three Docker demo gates all matched 12 outputs, nine traces, scoped synthetic fixture-copy measurements, separate manual controls and exact hosted rules and jobs. See records/baseline.md."
---

# Measure the complete current gate

Record the tested commit, runner/OS, runtime versions, tool and lock pins, working directories, commands and exact check names. Include test node IDs or unittest IDs, parameter cases, subtests, skips and reasons. If a runner has no collection mode, record stable cases from its runner output. List the current hosted jobs and the exact branch rules using an authenticated read-only query. Distinguish hosted required jobs from local and manual jobs.

Run the applicable full suite and representative entry points three times on identical input. Record cold setup and warm measurements separately. For Actions, record queue, checkout, dependency setup, test and artifact/deploy stages separately. Read existing logs for deploy evidence. Leave live publish and deploy events to their regular authorized workflow.

Trace `configs/demo_weather.yaml` through `gx_generator.py`, `gx_consumer.py` and `end_to_end.py`. Count parse and validation work. Pass one validated, immutable config to suite generation and validation within the same run. Test changed YAML and preserve separate GX contexts when they mutate state. Compare `generator-tests/TESTS.md` and `tests/check_demo_weather.py` for equivalent expected fields.

Trace callers and measure reads, parses, validation, hashing, setup and subprocess starts. List candidate duplicate assertions by covered invariant, input, observable effect, layer and execution environment. Record the unchanged baseline paths and any commands that could not run. Use this inventory to narrow step 02 and amend any missing paths before starting it.
