---
gist: "Read me when: fixing a reused CSV that still shows rows from an earlier extraction."
---

# Clear stale CSV rows after an empty extraction

`write_csv` calls `touch()` when it receives no rows. That creates a new empty file but keeps old bytes in an existing file. The demo runs in a fresh directory, so it misses the second case.

## Approach

Add a regression test that writes twice to the same temporary path. Confirm that it fails on the current implementation. Change the empty branch of `write_csv` only. Include the regression in the existing Docker demo suite and keep all existing checks.

See the [goal](./goal.md) and [specification](./spec.md) before execution.

## Steps

| Step | Goal | Depends on |
| --- | --- | --- |
| [01-empty-csv](./steps/01-empty-csv.md) | Make each CSV represent the current input to `write_csv`, including an empty list of rows. | None |

## Parallelism

One step owns the fix, its verification and the related documentation. Run it in a separate worktree.

## Risks

A new destination hides the stale data. Seed the target with real CSV bytes and check the entire file after the empty write. A missing file is also a failure.
