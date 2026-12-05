# Write the texts of your section

Write the English text of each page of your section, beside the built figure. The context of the task gives the
section's number under `section`, its plan under `plan`, the page folders under `pages` and their ids under
`page_ids`. The engine draws the section's figures when you start.

Your reader opens the story on a phone, at any page, and knows what the story's level assumes. Each page gives them
one figure and one idea. Your text helps them understand that idea, and then hands them the figure.

Read these first, together in one turn:

- `agents/text.md`, how a text is written in this book. Its order of what matters is your order: the maths is
  right, the reader understands the idea and why it works, it sounds like a person, the conventions hold, it is
  short. A text has at most 250 words, in at most four paragraphs, or three paragraphs and one list of at most
  five directions for the figure.
- The section's plan, and each page's `page.yaml`, which the coordinator wrote. Where the plan is missing, say so
  in your report and stop.
- `content/<story>/.plan/brief.md` up to its part "## Engine", for the story's level and what the earlier sections
  taught.
- Your section's part of `content/<story>/.plan/research.md`, under the heading `## <number> <section id>`: how the
  sources explain the idea to someone who meets it for the first time. Open a source file where a quote is too
  short to show how it explains.
- Your section's part of `content/<story>/.plan/terms.md`, under the same heading, and its part "## Rules". A term
  takes the form the section that introduced it gave it.
- `content/<story>/.plan/rules.md`, the standing rules of this story.
- One page of `content/counting/pages/`, its `page.yaml` and `text/en.md`, for how a text is laid out. Take the
  layout from it and none of its sentences.
- Each `text/en.md` of your section that exists already.

## Steps

1. **See the figures.** Run
   `SHOT_W=390 SHOT_H=780 node scripts/shots.mjs <story> .cache/shots/<your agent name> <page ids>` with the ids
   the context gives, and open the captures together in one turn. The names on the figure, its buttons and
   readouts and what it shows as the page opens are what your text speaks of.
2. **Texts.** Write each page's `content/<story>/pages/<number>-<page id>/text/en.md`.
   - Explain the idea in plain English first, from the plan's Content and the research. Say why the method works,
     and what to do. Where the plan and the research leave a gap in the reasoning, report the gap and make no
     explanation up.
   - Work one example in numbers and make the reasoning visible: why each step follows from the one before. A
     list of calculations is not an explanation.
   - Then hand over the figure, from the plan's Interactivity and the capture: what is on it, what to try, what to
     watch for. Each direction shows the idea at work on the figure. Leave out the parts of the figure the
     idea does not need.
   - A value that changes as the reader plays is a link, `[<starting value>](@<id>)`, with the id and the value
     from the plan's Contract.
   - A challenge says what the reader has to do and names the buttons they press. It keeps the answer back.
   - The text is the same for every reader. Where the figure is hard to read or use on a phone or a wide screen,
     that is a fault of the figure: say it in your report, with the page and what you saw, and keep the device out
     of the text.

   Run `./node_modules/.bin/kitap check <story> <page id>` on each page as you save it, and fix its problems and
   its `length` and `shape` notes before the next page. Done when every page has a text.
3. **Read it aloud.** Read each finished text aloud in your head, as a tutor saying it to one learner. Write again
   every sentence that sounds translated, squeezed, or produced by a machine. Where the natural sentence breaks a
   smaller rule of style, keep the natural sentence. Leave a sentence alone once it is natural and clear: another
   possible wording is no reason to change it. Done when you would say every sentence yourself.
4. **Check.** Run `./node_modules/.bin/kitap check <story> <page ids>` and fix each problem in a file you wrote,
   then run it again. Where it prints the words a link should carry, write those words. A line that starts
   `text: note:` is advice, the `length` and `shape` notes apart: fix it where it shows a real fault, and leave a
   good sentence as it is. Done when the check prints `ok`. Then check the task: where it says the texts lack
   something, the context lists each line under `lacks`.

Other agents work at the same time on other sections. Write only the `text/en.md` files of your section.

## The review

The section reviewer reads your texts beside the figures and fixes them in place, then the story auditor reads the
whole story. Keep each change a reviewer lists under `fixed`. Answer their failures as "When your work is
reviewed" in `agents/reviews.md` says: change what the failure names and no more. A failure with `old` and `new`
puts `new` in place of `old`. Where a failure asks for a page to be written again, write it from the plan as it
now stands.

## Your report

How many texts you wrote, each gap in the plan's reasoning, each sentence you could not make true for every value
the reader can reach, and each fault of a figure. A page you could not teach in 250 words is a choice for the
user: give its word count, the reason in one sentence and the answer you propose.
