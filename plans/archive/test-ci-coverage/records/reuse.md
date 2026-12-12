# Configuration and fixture reuse

The candidate reads explicit YAML once per `run_pipeline(config_file=...)`. Each stage receives a deep copy before its existing section merge. A supplied empty mapping is a snapshot. A path controls the read only when no snapshot is supplied. `CONFIG` dictionaries retain their identities. Standalone loaders still read their own input. Imports still load the default once per module. A later explicit call reads again. A call without a config path uses the existing stage state. The shared loader performs no schema validation. GX expectation and data validation remain separate.

The demo fixture copy now excludes `.venv`. Its child uses the calling Python executable and still copies all tracked inputs and existing GX state needed by the demo. The Docker build already excluded `.venv`. No GX context or process-global configuration cache was added.

## Measurements and scope

The [baseline](baseline.md) ranked a synthetic 598 MiB environment copy at 0.278–0.449 seconds, five explicit YAML parses at about 10.4 ms under profiling, and GX imports at about 4.1 cumulative profiled seconds. The copy probe is not a measurement of the real environment. Separate GX contexts and processes have different mutable state and are outside this reuse. The one-snapshot change also ensures all five stages observe the same explicit file contents. The four saved parses are a small cost relative to GX setup. The unchanged full gate must be measured separately.

The candidate real end-to-end trace recorded five TEMPLATE reads and parses, unchanged from baseline, and one demo read and parse, down from five. Instrumentation observed `Path.read_text` and `yaml.safe_load` inside the shared configuration reader. This is a single instrumented run, not a runtime comparison. The candidate demo check passed the exact 12-file CSV comparison.

## Regression evidence

Four durable focused unittests passed. They check one explicit parse, all five stage mappings and dictionary identities, direct loader precedence and derived paths, an empty snapshot, independent nested data, and the no-config call state. A same-size same-mtime edit was read on the next explicit call. Malformed YAML raised the parser error. A configured stage value and relative CSV directory reached the consumer. These checks use stubbed pipeline stages to isolate configuration behavior. The separate demo run exercised real GX stages.

A scratch mutation removed the deep copy. The focused isolation test failed because a consumer list acquired the generator's added value. A scratch CSV with one changed data value failed the retained comparator with one missing and one extra row. The passing generator fixture produced `pass_TEST_TABLE` and the same four missing `mostly` warnings as baseline. The combined adversarial fixture still stopped on malformed meta JSON. Raw regression, mutation, fixture and trace output is held outside Git in the execution scratch directory.

The same durable test class runs under manual unittest discovery and as a prerequisite of the demo checker. A focused run took 0.015 seconds reported by unittest and 0.08 seconds wall time including interpreter startup. The real CLI and 12-file comparison follow the prerequisite unchanged. The parent execution retains the stock full gate and Docker measurement as separate checks.

The demo child now runs the actual CLI with `runpy` and observes the real stage loaders in the same process. It requires one explicit read and parse, bounds default reads from one to five, and compares each stage direct explicit load and default load with its corresponding configuration. The current run observed five default reads. A scratch mutation that made the consumer ignore the snapshot failed the explicit-read check with two demo reads. The real pipeline still runs once, followed by the same 12 CSV comparisons.
