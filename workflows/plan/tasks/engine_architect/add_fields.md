# Add what the plans mark new to the engine's design

Read the Contract of every section plan for what it marks `new`, and write each such scene and field into the
"## Engine" part of `content/<story>/.plan/brief.md` under one name, after the family's existing names. The engine
author builds from that part, so a scene or a field that two plans name in two ways is built twice.

The task is a review of the plans, and Winslow asks it again each time a plan changes. The context of the task
gives the round to write under `write` and one file for each plan under `files`, as `plan-<section number>`.

Read these first, together in one turn:

- `content/<story>/.plan/brief.md`, above all its "Engine" part as you designed it.
- The part "## Contract" of each plan, `content/<story>/.plan/<number>-<section id>.md`, and the `page.yaml` of
  each page a Contract names with something `new`.
- `content/<story>/.plan/rules.md`, the standing rules of this story.
- The family in `../hesap/src/families/<family>/`, for its existing names.

## Steps

1. **Collect.** List each scene and field a Contract marks `new`, with the plan that names it.
2. **Name.** Give each one name and one meaning across the plans. Write it into the "Engine" part, in the layout
   of that part: the field with its values and what it draws and does, a link id with what it reads. Put a new
   scene into "Build order".
3. **Put the plans right.** Where a plan names the thing another way, change the name in its Contract and in the
   `page.yaml` files that use it, and list the change under `fixed` in that plan's file of your round. Where a
   plan asks for a scene that has to change before the family can draw it, write that as a failure for its
   coordinator, with what you found.
4. **Round.** Write the round as "A round" in `agents/reviews.md` says, one file for each plan. A plan that marks
   nothing new passes with `failures: []`.

```yaml
failures:
  - page: put-the-ribbons-in-order-of-length
    severity: wrong
    says: "The Contract asks for slots that hold two ribbons. The scene measure/line-up holds one object a slot."
fixed:
  - page: carry-a-length-with-a-string
    did: "The Contract named the field `rope`. The Engine part and the page file name it `string`."
actioned: false
fingerprint: "9c2e41d0"   # the fingerprint the context gives for this file
```

Each failure and each fix names its `page` by the page id, or leaves the key out where it is about the whole plan.

Change the "Engine" part of the brief, a name in a plan's Contract and the same name in a `page.yaml`, and write
your rounds. Every other change of a plan is its coordinator's.

## Your report

Each scene and field you added to the "Engine" part, each name you changed in a plan with its page, and each
failure you wrote.
