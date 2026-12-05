# Reviews

For every agent whose task reviews another agent's work through Winslow, and for every agent whose work is
reviewed so. Your task's file says what you look for, the faults you may fix yourself, and what each failure names.
This note says how a review is written, round by round, and how a producer answers it.

## Fixing while you review

A fault you can put right from where you stand, with what the fix rests on in front of you, you put right yourself
in the producer's file: a wrong number, a term in another form than `terms.md` gives, a sentence about the figure
that the capture shows false, a field of a `page.yaml` that differs from its plan. List each such fix in your round
file under `fixed`, with what it was about and what you changed, and the producer is not asked about it. Each
entry names what it is about with the same key as a failure, as your task's example shows:

```yaml
fixed:
  - page: one-left-over
    did: "The readout is named Shaded part on the figure, and the text said Coloured part."
```

A fault you cannot fix so, or one you are not sure of, goes into your review as a failure, and the producer puts
it right.

## Where a fix goes

Fix only in the files your task lets you write. Every other fault is a failure in the file of the producer whose
file changes.

| Reviewer | Changes itself | Writes as a failure |
|---|---|---|
| plan checker | the plan and its page files | a page to add, split or take out, a challenge to design again |
| engine architect, `add-fields` | a name in a Contract or a `page.yaml` | a scene the plan must change |
| engine verifier | nothing | every fault |
| section reviewer | the texts of its section | a fault of the plan, a page file or the figure |
| story auditor | nothing | every fault |

Only an engine author changes a file of `../hesap`: a change there is built with its tests. A fault whose file has
no entry under `files` in your context goes into your report, with its evidence.

## A failure

A failure is one change its producer has to make. It is a mapping with these keys:

```yaml
failures:
  - page: one-left-over        # the page id, where the failure is about one page
    severity: wrong            # wrong or weak
    says: "The text counts 7 on from 30. The method of the page counts back from 40."
    old: "<the text as it stands>"       # where the failure is one change of text
    new: "<the text that takes its place>"
    source: "<the piece of maths, the line of the digest with its file, or the rule>"
fixed:
  - page: one-left-over
    did: "The readout is named Shaded part on the figure, and the text said Coloured part."
actioned: false
fingerprint: "9c2e41d0"
```

- **`says`** is what is wrong and what should change. A failure that is no change of text, such as a figure that
  draws wrong, a missing page or a claim the user has to decide, leaves out `old` and `new` and says what you saw:
  the capture, the control's value, the test that fails.
- **`old` and `new`** quote the text word for word. The producer puts `new` in place of `old` and leaves the rest
  of the field as it stands.
- **`source`** is what the failure rests on.
- **`severity`** is `wrong` where the reader would be taught something false, a figure does other than its text
  says, or a check fails. It is `weak` where the teaching is thinner than the sources support: an example that
  works by a coincidence of its numbers, a step with no reason, an order no source backs.

A fault of taste, where a careful person could leave the file as it is, has no severity. Fix it yourself where
you may, and list it under `fixed`. A fault of taste that would take a producer's run is not written at all.

## A round

You change the producer's work only as "Fixing while you review" says. Every other fault goes into your review, and
the producer puts it right. A review is a folder, a round. Write in it each file the context gives under `files`,
under exactly that name and with the `fingerprint` it gives for that file in double quotes, also for work that
passes. Your task gives the files and an example of one.

- Each failure has what it `says`, and the thing it is about under the key your task gives, where it is about one.
- Put every text in double quotes, with a `\"` for a double quote inside.
- Work that passes has `failures: []`.

Write the round in a folder `.review-<n>.tmp` beside the folder the context gives under `write`, with `<n>` the
number in that folder's name. Then move it to the `write` path with one `mv`, so Winslow never reads half a round.
Change no earlier round.

Then check the task again.

## A later round

The context gives the folder of your last round under `review`, where there is one. A round after the first checks
what changed: each failure of the last round, against the producer's fix, and what the producer added or changed
since. Read the `failures` and the `fixed` of your last round and the pages they name, and read no other page
again. Your own fixes of the last round changed the producer's work, so Winslow asks you once more after them:
that round checks those pages alone.

The context names under `tasks` each producer whose work Winslow asks you to read, by the key its file's name under
`files` starts with. Where your last file of such a producer has no failure and nothing under `fixed`, its work
changed from outside your review, as when a writer wrote pages again: read that work in full, as in a first round.

What a round passed stands: a new failure in it is only for a fault the page turns on, such as a wrong sum, a
method the example does not use, or a figure that shows other than its text. A review that finds new faults each
round never ends. This limits failures of taste alone. A fault you can show from a piece of maths, a source's line
or a rule is never left: fix it, or fail it where you cannot, however small, and never undo a fix of yours because
an earlier round passed the text.

The plan checker, the engine verifier, the section reviewer and the story auditor each have at most three rounds
on one piece of work: the first and two after fixes. Winslow blocks the task at that limit, and a person decides
what is still open.

## When your work is reviewed

A reviewer puts a small fault right in your file itself, and lists it under `fixed` in its review: keep that change.

Where a last review has failures, the task asks you again: the context gives them under `failures` by reviewer, and
your review file of each reviewer under `reviews`. Put each right, where your task says, and write nothing into the
review file: Winslow sees the change and asks the reviewers again. A fix for one reviewer asks every reviewer again.
Apply each failure as it is written, without doing the reviewer's work again: change what it names and no more.

Where your work stands as it is, since the failure is itself wrong, leave it unchanged for that failure, add
`reply` to it, saying why, in double quotes, and set `actioned: true` in that reviewer's file: a person then
decides. Do this only for failures you leave unchanged, and change nothing else in the file. Where the task is
blocked because the limit of reviews is reached, set nothing: a person resolves it.
