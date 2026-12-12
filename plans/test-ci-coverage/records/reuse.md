# Configuration and fixture reuse

The candidate reads explicit YAML once per `run_pipeline(config_file=...)`. Each stage receives a deep copy before its existing section merge. A supplied empty mapping is a snapshot. A path controls the read only when no snapshot is supplied. `CONFIG` dictionaries retain their identities. Standalone loaders still read their own input. Imports still load the default once per module. A later explicit call reads again. A call without a config path uses the existing stage state. The shared loader performs no schema validation. GX expectation and data validation remain separate.

The demo fixture copy now excludes `.venv`. Its child uses the calling Python executable and still copies all tracked inputs and existing GX state needed by the demo. The Docker build already excluded `.venv`. No GX context or process-global configuration cache was added.

## Measurements and scope

The [baseline](baseline.md) ranked a synthetic 598 MiB environment copy at 0.278–0.449 seconds, five explicit YAML parses at about 10.4 ms under profiling, and GX imports at about 4.1 cumulative profiled seconds. The copy probe is not a measurement of the real environment. Separate GX contexts and processes have different mutable state and are outside this reuse. The one-snapshot change also ensures all five stages observe the same explicit file contents. The four saved parses are a small cost relative to GX setup. The unchanged full gate must be measured separately.

The candidate real end-to-end trace recorded five TEMPLATE reads and parses, unchanged from baseline, and one demo read and parse, down from five. Instrumentation observed `Path.read_text` and `yaml.safe_load` inside the shared configuration reader. This is a single instrumented run, not a runtime comparison. The candidate demo check passed the exact 12-file CSV comparison.

## Regression evidence

Four focused scratch unittests passed. They counted five import parses and one explicit parse, checked all five stage mappings and dictionary identities, compared direct loader results against snapshot results, checked an empty snapshot, changed nested data in one stage and checked the others, and verified the no-config call keeps current state. A same-size same-mtime edit was read on the next explicit call. Malformed YAML raised the parser error. A configured stage value and relative CSV directory reached the consumer. These checks use stubbed pipeline stages to isolate configuration behavior. The separate demo run exercised real GX stages.

A scratch mutation removed the deep copy. The focused isolation test failed because a consumer list acquired the generator's added value. A scratch CSV with one changed data value failed the retained comparator with one missing and one extra row. The passing generator fixture produced `pass_TEST_TABLE` and the same four missing `mostly` warnings as baseline. The combined adversarial fixture still stopped on malformed meta JSON. Raw regression, mutation, fixture and trace output is held outside Git in the execution scratch directory.

The scratch regression harness is not a persistent automated test. Future work that changes this contract should reproduce these cases or add durable coverage. The parent execution retains the stock full gate and Docker measurement as separate checks.
