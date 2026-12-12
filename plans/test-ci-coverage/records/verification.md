# Verification

The measured implementation head is `108260f970d5a16d3957e64c4d1ec8a41c1a5a5a`. Its baseline is `8a0781f415113d1c0d87f8ac495fcc51e5aee55a`. The separate record and later plan bookkeeping are not part of those measured trees. The comparison uses clean detached local clones. See [baseline](baseline.md), [assertion ownership](assertions.md), [reuse](reuse.md) and [review](review.md) for the inventory, implementation and review decisions.

## Coverage and behavior

No old assertion was removed. The same demo checker compares the complete set of 12 synthetic CSV files, ordered headers and row multisets excluding run timestamps. Each full gate retains GX generation, validation and extraction. The candidate adds four lightweight configuration tests before the same real demo child. That child checks actual stage wrappers while running the pipeline once. A consumer forwarding mutation failed its read-count check. A separate deep-copy mutation failed the nested isolation check. A changed CSV row failed the retained comparator. These mutations used scratch copies.

The explicit YAML snapshot is read and parsed once per invocation. Direct loaders, stage-specific precedence and paths, independent nested configuration, unchanged dictionary identities, same-path same-mtime refresh, invalid YAML and no-config state have focused checks. The real stage trace observed five import-time default reads and one explicit read. The checker permits one through five default reads, so a safe future reduction is allowed. GX contexts remain separate. The generator passing fixture and the observed early malformed-JSON failure have the same boundaries as baseline. The other documented invalid rows are not claimed as executed.

The exact workflow file, job names, events, checkout pins, permissions, conditions, artifact and deployment behavior are unchanged. It has push and pull request triggers for main and no tag, dispatch, schedule, release, artifact or deployment stages. Both job contexts `check` and `controls` remain required under the baseline ruleset. A push skips pull-request-only range checks by design. A skipped, missing, stale, neutral or failed required check is not success.

## Paired local measurements

The local runner is Linux x86_64 WSL2. Both clean clones used the same external Python 3.12.3 environment for native runs. Docker used the existing stock script and its Python 3.11 image. Each side received a warm-up before three paired runs. Pair order alternated. These are warm measurements, not cold installation measurements. Raw logs and scripts remain outside Git.

| Full gate | Baseline seconds | Candidate seconds | Baseline median and range | Candidate median and range |
| --- | --- | --- | --- | --- |
| Stock Docker | 10.98, 10.81, 10.91 | 10.94, 11.16, 10.29 | 10.91; 10.81–10.98 | 10.94; 10.29–11.16 |
| Native demo with synthetic `.venv` | 4.61, 4.61, 4.67 | 4.38, 4.31, 4.30 | 4.61; 4.61–4.67 | 4.31; 4.30–4.38 |

The Docker paired candidate-minus-baseline differences were -0.04, +0.35 and -0.62 seconds. They do not establish a Docker speedup. The native differences were -0.23, -0.30 and -0.37 seconds. The median fell by 0.30 seconds, about 6.5%, in this synthetic setup. Each clone had the same disposable 598 MiB `.venv` tree and used the external interpreter. This result is not a measurement of a user's environment or a prediction for hosted runners. Three pairs do not characterize machine or network variance. Dependency builds were warm, and the image's unpinned dependencies can vary on a later build.

All paired demo runs passed the 12-file comparison. Docker control outputs and the six validated suite names matched pair by pair. The candidate Docker runs also reported four passing configuration cases and the real stage loader checks. Context, all plan preflights and tracked secret guard passed on both clean revisions. The existing pull-request range guard remains a separate hosted-only branch of the workflow.

Manual unittest discovery passed 33 baseline and 37 candidate tests, with no skips. All 33 original IDs and their outcomes matched exactly. The four added IDs are `test_config_snapshot.ConfigSnapshotTests.test_direct_loader_precedence_derivation_and_empty_snapshot`, `test_config_snapshot.ConfigSnapshotTests.test_invalid_yaml_raises`, `test_config_snapshot.ConfigSnapshotTests.test_one_parse_and_independent_nested_stage_configs`, and `test_config_snapshot.ConfigSnapshotTests.test_same_path_same_mtime_refresh_and_no_config_state`. Existing subtest code is unchanged. A separate subtest count was not collected. The full stock Docker gate on the earlier fixed review snapshot also passed the four cases, real loader checks and all 12 CSVs.

## Hosted evidence

Pending exact-head hosted check verification by the operator.

## Hosted implementation candidate

[PR #10](https://github.com/dullroar/metadata_driven_gx/pull/10) had base `8a0781f415113d1c0d87f8ac495fcc51e5aee55a`, implementation head `108260f970d5a16d3957e64c4d1ec8a41c1a5a5a` and synthetic candidate `b71246d9f8602502c4a3d1fd254d119f775a041a`. The candidate had the recorded base and head parents and its tree matched the head tree.

- `.github/workflows/context.yml` attempt 1 completed with `controls` (success), `check` (success). [Actions run](https://github.com/dullroar/metadata_driven_gx/actions/runs/49033031308)

The archive update requires an independent exact-head run before merge. The PR keeps that final hosted result and merge record.

Both jobs checked out `b71246d9f8602502c4a3d1fd254d119f775a041a`. The PR-only range scans succeeded in both jobs, as did the local scan of the same revision range. The hosted Docker log shows all four focused cases, checks of the real loaders and all 12 matching CSVs.
