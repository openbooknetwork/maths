# Put right the plan of your section

The plan of your section is whole when the build starts, so this task asks you only when a review of the build has
failures for the plan: the section reviewer or the story auditor found a fault of the plan or of a page file. The
context of the task gives the plan file under `plan`, its pages under `pages` and `page_ids`, the failures by
reviewer under `failures`, and each reviewer's file under `reviews`.

Read these first, together in one turn:

- The plan and the `page.yaml` of each page a failure names.
- Each review file the context names, for the `fixed` entries a reviewer made in your files: keep those changes.
- `content/<story>/.plan/brief.md`, for your section's lines and the "Engine" part.
- `content/<story>/.plan/rules.md`, the standing rules of this story.
- `workflows/plan/tasks/section_coordinator/write_plan.md`, for the plan's layout and the rules of a page.

## Steps

1. **Fix.** Put each failure right in the plan and in the page files, as "When your work is reviewed" in
   `agents/reviews.md` says. Change what the failure names and no more. A failure with `old` and `new` puts `new`
   in place of `old` and leaves the rest of the part as it stands. A page to add, split or take out starts in the
   plan: its Content, Interactivity and Contract, then its `page.yaml`. A page that already has a folder keeps
   its folder.
2. **Check.** Run `./node_modules/.bin/kitap check <story> <page ids>`. A line that starts `waiting:` is a text
   still to be written. Fix each problem of a page file. Then check the task.

A fix that changes the plan's part "## Header" asks for the Headers' agreement again, and every task of the build
waits for it. Say so in your report: the overseer runs the `plan` workflow again, then `build`.

Write only your section's plan and its `page.yaml` files.

## Your report

Each failure you put right, and each you left with a `reply`. Name each page whose text or figure has to follow
your change, and say whether a Header changed.
