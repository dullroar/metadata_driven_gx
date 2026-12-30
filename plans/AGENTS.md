# Plans index

<!-- IMMUTABLE HEADER: do not edit the text above the BEGIN marker. -->

This folder holds the plans for agents. Humans read `docs/` instead.

- One plan is one folder: `plans/<plan-name>/`. Copy `for-each-plan/` to start a plan.
- `goal.md` holds the goal and the Ralph loop prompt. `plan.md` holds the approach and step order. `spec.md` holds requirements and protected acceptance checks. `steps/` holds one file for each step.
- Each step cites its requirement IDs in `requirements`. The step format and recording rules are in the [step template](./for-each-plan/steps/00-step-template.md).
- A step is small. A small model or agent can implement, test and verify it alone.
- Run a plan in its own Git worktree, on its own branch. Do not work on `main`, because only a PR whose checks pass can change it.
- Steps that run at the same time must not touch the same files (see `touches` in the step front matter).
- A plan must survive a stop at any time. Another agent must be able to continue from the files in the repository. Record status and evidence in the step files.
- Runtime output goes outside the repository, in `~/repo-work/<repo>/<plan>/` (`%USERPROFILE%\repo-work\<repo>\<plan>\` on Windows). Do not track it, because logs can hold private data.
- Do not put PII, secrets or personal paths in a plan, because Git tracks plans and they can become public.
- Store inactive plans under [archive](./archive/). Keep their evidence readable. The archive includes the [legacy plan template](./archive/legacy-template/spec.md).
- Write in Simplified Technical English (ASD-STE100).
- This file is generated. Run `python3 scripts/build_indexes.py` after any change. Do not edit the list below by hand.

Read the list. Open only the plans whose "Read me when" line matches your task.

<!-- BEGIN GENERATED INDEX -->

* [empty-extract/plan.md](./empty-extract/plan.md)
  Read me when: fixing a reused CSV that still shows rows from an earlier extraction.
* [for-each-plan/plan.md](./for-each-plan/plan.md)
  Read me when: you want to see the format of a plan. (Template only. Copy this folder to start a plan.)

<!-- END GENERATED INDEX -->
