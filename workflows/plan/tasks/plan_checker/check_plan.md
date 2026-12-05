# Check the plan of your section

Check the plan of your section before anything is built from it, and fix it in place. A writer, an engine author
and a reviewer build from this plan, so a fault you leave in it is built three times and found at the audit.

The context of the task gives the plan file under `plan`, the page folders its Contract names under `pages`, their
ids under `page_ids`, the round to write under `write` and the one file of the round under `files`, as `plan`.

Read these first, together in one turn:

- The section's plan and the `page.yaml` of each of its pages.
- `content/<story>/.plan/brief.md` with its "Engine" part.
- The section's part of `content/<story>/.plan/research.md` and of `content/<story>/.plan/terms.md`, each under the
  heading `## <number> <section id>`, and the part "## Rules" of the terms.
- The part "## Header" of every other section plan.
- "What a text does" and "How long" of `agents/text.md`, and "The shape of a story", "Pages that connect an idea
  to the world" and "Challenges" of `specs/initial-release.md`: what a plan is measured against.
- `content/<story>/.plan/rules.md`, the standing rules of this story.

## What you check, in this order

1. **The maths.** Work every example and every claim of the plan's Content through yourself, from the numbers, by
   the method its page teaches. An example that reaches the right answer another way is a fault.
2. **One reading.** Test each example by "An example the reader can only read one way" in `agents/text.md`: each
   value plays one part, a wrong method gives a wrong answer, and nothing matches by chance. Try the wrong method
   the digest's "Errors" line names, and see that the example shows it fail.
3. **The figure.** Read each `page.yaml` beside the brief's "Engine" part: the scene is there or the plan marks it
   `new`, each field has a value that part allows, and each link id the Contract lists is one the scene gives.
   What the Interactivity says the reader does can be done with those fields, and the starting values follow
   from them.
4. **The challenge.** It is reached by the idea it names, with controls the section's pages taught. Count the
   choices a reader has: a goal met by trying each one is a guess, so it asks for a value the reader works out.
   Its readouts keep the answer back, and a reader at the story's level can do each draw with the sums the level
   assumes.
5. **The order.** Each "Assumes" of the Header is given by the level or by an earlier Header. Each term under
   "Introduces" is one the terms give this section. Each page uses only what the pages before it taught.
6. **The sources.** The approach is one the digest's sources support, and each error the digest reports for the
   section meets a page that lets the reader see it and correct it.
7. **The size.** A page holds one idea and one example that a text of 250 words can teach, with at most five
   things for the reader to try on the figure. A page with two ideas or two examples is two pages, or loses one.

## Steps

1. **Check.** Go through the list above, page by page.
2. **Fix.** Put right in the plan and in the page files what you can settle from the files in front of you: a
   number, an example that reads two ways, a field's value, a link id. List each under `fixed` in your round file,
   as "Fixing while you review" in `agents/reviews.md` says. A page to add, split or take out, and a challenge to
   design again, is the coordinator's: write it as a failure, with what you found.
3. **Run the check.** `./node_modules/.bin/kitap check <story> <page ids>`, with the ids the context gives. A
   problem that names a scene or a field the plan marks `new` stays until the engine has it, and a line that
   starts `waiting:` is a text still to be written. Every other problem is a fault: fix it, or write it as a
   failure.
4. **Round.** Write the round as "A round" in `agents/reviews.md` says, and a later round as "A later round"
   there says: it goes through the list above only for the pages that changed.

## The round file

A round has one file, for the coordinator. Each failure and each fix names its `page` by the page id, or leaves
the key out where it is about the whole plan. A failure has its `severity`, `wrong` or `weak`, as "A failure" in
`agents/reviews.md` gives them. Where the plan passes, write `failures: []`.

```yaml
failures:
  - page: one-left-over
    severity: wrong
    says: "The page holds two examples, 37 and 52. Split it, or drop 52."
    source: "The size: one page, one example."
fixed:
  - page: one-left-over
    did: "The Content counted 7 on from 30. The method of the page counts back from 40: the example now does."
actioned: false
fingerprint: "9c2e41d0"   # the fingerprint the context gives for this file
```

Write only the section's plan, its `page.yaml` files and your rounds.

## Your report

The count of faults you fixed and of the failures you wrote, and each point where the brief's lines for the section
do not fit what the sources ask.
