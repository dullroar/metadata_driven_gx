# Agent contract

Turns tabular validation metadata (CSV rows) into Great Expectations suites, runs them against supplied data, and flattens results into reviewable tables.

## Standing rules

- Before changing this repository's structure, read [repo-template](https://github.com/dullroar/repo-template) and [ralph-looper](https://github.com/dullroar/ralph-looper). Account for their layout, plan format, generated indexes, worktree rules, and validation commands in the change.
- Start work on a branch. Do not commit directly to `main`.
- Write in Simplified Technical English. Use short sentences, simple words, and consistent terms.

## Load context in this order

1. Read this file.
2. Read `README.md` and the indexes in [docs](./docs/README.md), [memory](./memory/AGENTS.md), [plans](./plans/AGENTS.md), and [scripts](./scripts/AGENTS.md).
3. Use the index entries to open only documents and scripts that match the task.
4. For a large file, search its headings and read only the relevant ranges.
5. Stop loading when the decision, intended files, constraints and validation method are known.

User instructions take precedence over repository guidance. When sources conflict, prefer: user
instruction, this file, `docs/design/`, the named plan, domain documentation and references,
`memory/`, implementation and tests, historical notes.

<!-- BEGIN SHARED IMPLEMENTATION RULE -->
## Implementation rule

Before planning or changing code, confirm the need and trace the callers and data. Choose a solution in this order: existing repository code, standard library or platform features, installed dependencies, then a small complete implementation. Justify each new dependency, abstraction or option with a current requirement. Remove obsolete code when the contract permits it. Preserve security, accessibility, validation, error handling, correctness and effective tests.
<!-- END SHARED IMPLEMENTATION RULE -->

## Test maintenance

For each explicit end-to-end run, read the YAML once and give each stage an independent copy of its parsed data. Keep import defaults and direct loaders working. Test parse counts, direct loads, nested state isolation, and a later read of changed content at the same path. Keep GX contexts independent when they mutate state.

Before adding an assertion, find its existing owner and the gates that run it. Retire an assertion only when a retained assertion covers the same input, invariant, and boundary. Update every affected requirement and gate link. Run `bash scripts/test_docker.sh` for the stock Docker demo gate. The native `python tests/check_demo_weather.py` uses a temporary copy and excludes `.venv`. Identify the exact candidate revision for checks. Report skipped, missing, stale, neutral, and failed checks separately. A skipped check is not a pass.

## Context ownership

- Universal rules belong here.
- Architectural reasons belong in `docs/design/` (one premise per file).
- Non-obvious findings that cost time to discover belong in `memory/` (one topic per file; edit the existing topic, do not append a rival).
- Execution state belongs in `plans/`; deterministic automation in `scripts/`.
- Routed Markdown files start with `gist: "Read me when: ..."` front matter. Existing `Read when:` entries also work. Scripts use a `Run me when:` line in their first 25 lines.
- Edit the documentation index by hand. Regenerate marked sections with `python3 scripts/build_indexes.py`.

Do not duplicate a fact across layers. Correct its canonical source.

## Planned work (spec-driven)

- Work only on a named plan in `plans/<plan>/` or an explicitly identified off-plan task. Copy [the plan template](./plans/for-each-plan/) to start a plan.
- Once its spec is approved, proceed through the steps without asking permission for routine work. Failed tests and dead ends inside scope: diagnose, repair, continue. Return to the user only for a new decision: contradictory requirements, scope expansion, or an action outside the spec's delegated authority.
- Acceptance checks named in the spec are protected. Never weaken, skip or delete one to get green; if one cannot pass as written, escalate.
- Parallel steps must have no dependency between them and no overlapping `touches`; if independence is uncertain, serialize. After parallel steps merge, run the spec's combined validation.
- A step is done only with recorded evidence. Report unavailable verification honestly.
- Retiring a rule, correcting documentation, and tolerating a known violation are different outcomes. Record which one applies in the [specification](./plans/for-each-plan/spec.md#exceptions-and-retirements).

## GX regenerates GUIDs and timestamps on every run -- don't treat that as a real diff

`environments/demo_weather/` is a committed, fully worked example: its GX suite JSON,
checkpoints, and flattened `output/*/*.csv` results are already generated and checked in.
If you (or the user, while you're watching) re-run `end_to_end.py` or any individual
stage (`gx_generator.py`, `gx_consumer.py`, `gx_validations_extractor.py`) against that
same environment, or against any other environment whose output is committed, expect
`git status`/`git diff` to show files as changed even though nothing about the demo
itself changed:

- Every suite/checkpoint/validation-definition JSON under a `gx/` tree carries an `"id"`
  field -- a GUID Great Expectations assigns fresh each time that object is (re)created.
  Re-running the generator or consumer reshuffles these even when every expectation's
  actual content (table, column, expectation type, kwargs) is identical to what's already
  committed.
- Every row in `output/*/*.csv` (written by `gx_validations_extractor.py`) carries a
  `run_date` column -- the wall-clock time that particular validation run happened.
- Data-docs HTML under `gx/uncommitted/` is gitignored already, so it shouldn't show up
  at all -- but if you ever see it staged, that's also churn, not content.
- Plain filesystem modified-times on unchanged files are not something git tracks or
  something you need to reason about at all -- only file *content* matters here.

**What to do about it:**

- Before staging or committing anything in this area, run `git diff` (not just
  `git status`) on any changed file under a `gx/` or `output/` tree and actually look at
  it. If the only lines that changed are `"id": "<guid>"` values and/or a `run_date` /
  timestamp column, that file has no real change -- `git checkout -- <path>` it (or leave
  it unstaged) rather than committing regenerated noise, and don't report it to the user
  as a meaningful change.
- If a file's diff mixes that kind of churn with an actual content change (a different
  `success`/`unexpected_count`/`observed_value`, a new or removed expectation, a changed
  kwarg, an added row), treat the whole file as genuinely changed and let it through
  normally -- don't try to hand-filter out just the GUID/timestamp lines from a real
  change, and don't hide the real change from the user.
- If the user explicitly asks you to regenerate and commit fresh demo output on purpose,
  that's a normal, intentional commit -- this guidance is about not mistaking routine
  regeneration for something worth flagging or committing when nothing substantive moved,
  not about refusing to ever update the committed example.

## Update RELEASE_NOTES.md in the same commit as whatever it describes

This repo tracks its version in commit message prefixes (`vX.Y.Z: <summary>`, no git
tags) and in [RELEASE_NOTES.md](RELEASE_NOTES.md). Whenever you make a change worth its
own version bump -- the user says so explicitly, or you're about to commit something a
future reader would want called out (a new script, a behavior change, a fix to
something documented elsewhere in this repo) -- add an entry to the top of
RELEASE_NOTES.md in that same commit, and use the matching `vX.Y.Z:` prefix on the
commit message itself. Don't wait to be asked a second time; this instruction is the
standing ask.

## Controls

Do not weaken the controls. You may run the local checks at any time. CI runs them in all cases. Do not change or disable the controls, the pin (`scripts/controls-requirements.txt`), `controls.toml` or the workflows to make an unrelated task pass. The driver checks the gate and `touches` of each step. A change to the gate or a file outside `touches` fails the step. Send each piece of work to the cheapest executor that can do it, and let the gate decide if the work is done. The full policy is at https://github.com/dullroar/ralph-looper/blob/main/docs/routing.md.

## Validation

Run the smallest check that proves the change, then `python3 scripts/check_context.py` for any change to Markdown, memory, plans, or scripts.

## Safety

Do not commit credentials, personal data, personal filesystem paths, private host names, or sensitive record-level examples. Use placeholders and aggregate evidence. Do not push, publish, force-push or add a remote without authorization. When the user says "PR it" or runs `/prit`, that is authorization to push the current branch, open a PR, merge it and delete the merged branch (see `docs/prit.md`). It does not cover other branches, force-push or a new remote.
