# Clear stale CSV rows after an empty extraction

## Ralph loop prompt

> Read AGENTS.md and this plan’s goal, plan and spec. Check the approval state before execution.
> In the assigned worktree, read the step and its resume notes. Check Git status and history.
> Limit changes to the declared paths. Run the full gate. Fix in-scope failures without weakening a check.
> Record evidence for completed work. If interrupted, save progress and the next action. If blocked, record the decision needed.
> Commit the step on its branch. Keep logs and sensitive data outside the repository.

## Goal

Make each CSV represent the current input to `write_csv`, including an empty list of rows.

## Done when

All three named tests run and pass. The Docker suite includes the new cases and still runs the config tests, pipeline and all sample comparisons.

## Out of scope

Keep validation logic, retention settings, committed demo data and other output paths unchanged. Do not clean up past runs or contact live systems.
