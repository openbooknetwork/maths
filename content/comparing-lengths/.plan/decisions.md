# Decisions of `comparing-lengths`

The state of each step of `agents/overseer.md`, and each decision with its reason.

## State

- Brief: drafted on 2026-11-22 from `specs/stories/comparing-lengths.md`. The user said "start with 10, 11, 12", which is leave to
  run every step without a stop, with each choice recorded here.

## Decisions

- `story.yaml` has `draft: true` until the story is built and read.
- Research: `research.md` from curricula of four countries and 14 teaching sources read in files, 4 unread with each
  point covered by another source.
- Terms: `terms.md` written, 22 glossary rows and 15 rules.
- Final brief, decided in the user's place:
  - Height and width are lengths with their own words in 010, with no section of their own, as the sources teach.
    Width comes in 010 since the opening sets a sofa against a doorway. "Depth" is out, and the text says "from
    front to back", as the terms decide.
  - The third object comes before units: every source orders them so.
  - Ordering stays with side by side, as IM lesson 1 teaches it.
  - "The longer the unit, the fewer of them you need" stays in 030: Measure Up's first graders state it, and the
    beginner level takes US grade 2.
  - The page on two people's hand spans moves to `centimetres-and-metres` 010, which opens on hand spans that
    differ: the US places the need for standard units in grade 2, with the centimetre. The hand span's glossary row
    moves with it.
  - Paper clips stay the units, loose and snapping end to end, and cubes stay out, since the glossary makes a cube
    a one.
  - 030 teaches that the first unit starts where the object starts and that the units are all the same length, as
    IM and Oak do.
  - 010 teaches that an object keeps its length when it moves or bends, as Bremen and Lesson Research do: the
    carried string of 020 rests on it.
  - Lengths are compared in words. The signs <, > and = stay out, as the US and Japan grade 1 documents have them.
  - "Start line" stays, the brief's word and the everyday name for where a race starts.
  - The glossary rule on "gap" now reads that gap is said of a number line and of units laid along a length: every
    source says "no gaps or overlaps". This changes a rule of the glossary, a choice for the user to confirm.
- Engine design: the brief's "Engine" part, 2026-11-22, one scene `measure/line-up` in a new family `measure`, goals `in-order`, `fill` and `longer-by`. The goal `fill` replaced `fit`, whose fitting stick was always the shortest, so a reader could solve it without the string.
- Section plans: all three written, 2026-11-22. 010 has six pages and challenge 710, 020 three pages, world page 610
  and challenge 720, 030 five pages, world page 620, challenge 730 and the end page 810.
- Order check, decided in the user's place:
  - 720 draws 4 or 5 sticks, up from 3 or 4, as the rough map had: with the notes "too long" and "leaves room", 3 or 4
    sticks let a reader find the stick by trying in a few Checks.
  - 030 counts how much longer by the clips that reach past the shorter object's other end, with no − sign: the story
    needs only `more-and-less`, and subtraction is taught in `adding-within-20`.
  - 730's object is a straw: 350 makes a pencil a unit 5 clips long. The goal reads `straw: [lo, hi]`.
  - 230 and 610 both carry the string from a space or a doorway: 610 is the world page that answers the opening on
    110, so it stays.
  - 320's catch under `lay: free` is taken into the Engine part as the plan writes it: a clip of 22px dropped to the
    centimetre is too fine on a phone.
- Pages written for all three sections, 2026-11-22. 730's worked example goes back outside the drawn range, a straw 10 clips long and a ribbon 3 clips longer, as `agents/text.md` asks of a challenge's example: the order check had asked for one inside the range, which was wrong. The reviewer of 030 makes the change.
- Engine step 1, `measure` 010 `side-by-side`: built 2026-11-22 with 247 tests passing, `kit/move.js` taken from `counters`, and sent to the verifier. Step 2 started.
- Engine step 1 verified 2026-11-22: faults. 710 on a phone scaled places to 26 to 37px and set ribbon ends 7.6px apart, a tap was promised on 120, and the order words lacked tests. Sent back to the author with step 2.
- Engine step 2, `third-object` with the goal `fill`: built 2026-11-22 with 255 tests passing, and the step 1 faults
  fixed. Sent to the verifier. A tap on the string picks the stick under it, so a reader can pick the stick the string
  lies on.
- 710 draws 4 ribbons at least 4 cm apart, and starts them in their places at random distances from the start line
  with no tray, as the rough map had: four places and four tray rows need about 430px, and a phone of 780px gives the
  stage 383px. The plan and the text of 710 follow at review.
- Engine step 2 verified 2026-11-22: faults. The tests failed on an unassembled string, a stick dragged out of the space pushed another into it, the tip swallowed 720's tap, the string could not be stretched or carried by keys, pins hid the letters, and the `fill` draw lined sticks up with the posts. `fill` now draws `at` from 3 to 12 cm with no two other ends within 2 cm. Sent back with step 3.
- Engine step 3, `units` with the goal `longer-by`: built 2026-11-22 with 267 tests passing, the step 2 faults fixed,
  and 710 drawn with no tray. The whole story builds and checks. Under `lay: snap` a clip dropped anywhere along the
  object lands at the far end of its row, as 310 needs. Sent to the verifier.
- Review: three section reviewers dispatched at once with the verifier, since the engine draws every scene.
- 720 at 390px with the text card open scales its places to about 32px: the card takes the stage's height. Kept,
  since the card closes.
- Review of `side-by-side` done 2026-11-22, four pages changed, 710 rewritten for the draw with no tray. The brief's `in-order` row follows. Left for the author: the note "Every ribbon needs a place." can no longer show, and the draw's comment still speaks of the tray.
- Review of `units` done 2026-11-22, seven pages changed. 620 answers its own questions with a worked case of other numbers, a hall 9 tiles wide and a rug 7 tiles long, as `agents/text.md` asks. The brief's `lay` row follows the engine. Left for the author: the box of clips reads as a lined card, 810's ruler runs past the bench, and 730's roll covers the place number 2.
- Review of `third-object` done 2026-11-22, all five pages changed, 210 cut to 401 words and kept there: its three outcomes of a third object are the lesson. All three sections are reviewed.
- Engine step 3 verified 2026-11-22: pass, every page at 390 and 1400 with no console errors, 730 solved in one Check in 12 draws. Four small points left for the author: a wrong comment on a clip's width, a shadowed name, the hall's lead line and the gap tests of 320. Audit 1 started.
- The author's leftovers are in, 2026-11-22: the dead note is gone, the box of clips is an open box with clips in it, 810's ruler stays on the bench, and place numbers stand at the top left so 730's roll no longer covers them. Audit 1 read the story before these.
- Audit 1, 2026-11-22: faults. Decided in the user's place:
  - The sofa goes through the doorway arm first, so its length from front to back must fit the doorway's width: a
    thing carried through a doorway fits by its extent across the way it moves. 110 and 610 say so, and 610's sofa
    is drawn from above with both its lengths, front to back and arm to arm, so the reader picks the one that counts,
    as the digest's error of the wrong side of a piece of furniture asks.
  - 150 draws the box and the book so their width reads as the length across them.
  - 710's goal holds when every ribbon is lined up at the start line and in order, and a wrong Check says the order
    is wrong without naming a pair: the note named the pair to swap, so swapping by the note sorted the row with no
    comparing.
  - 720 and 730 take one Check for each draw: a wrong Check gives its note in the reader's own numbers and Check
    rests until Another one. Trying each stick, or halving the ribbon by the notes, reached the tick in a few Checks.
    The rule that a reader reaches a challenge by knowing wins over a change taking the Check back, as in
    `skip-counting`, where a wrong Check restarts the jumps.
  - 730's ribbon pulls out as the string pulls from its ball, and its text says so, so the control is one the story
    taught.
  - 620's example takes a hall of 10 tiles and rugs of 7 and 5, so its answers differ from the figure's.
  - Smaller: 620's letter tags cover tile 3, 730 says lengths compare only from one start line against section 020,
    810 says "rulers marked in the same unit", 110 says the sofa fits when it is as long as the doorway is wide or
    shorter, and 210 and 220 end the reading's sentence with a full stop.
- Audit 1's engine faults are fixed, 2026-11-22: 710 holds with every ribbon lined up and names no pair, 720 and 730 take one Check per draw with notes in the reader's numbers, the rooms of 110 and 610 are drawn from above with the sofa 180 cm arm to arm, 150 stands its box and book on the bench, and 620's tags stand off the tiles. The three reviewers bring the texts in line, then audit 2.
- Audit 2, 2026-11-22: every audit 1 fix holds. Five faults from the fixes, sent to the author: 610's reading is cut
  off on a phone, 730 could lock a solved draw as wrong, 720's ring moved after the lock while the note named the
  first stick, 610's string ran off the stage, and the doorway stood in a second wall in place of the wall between the
  rooms.
- 110, 610 and 720 follow audit 2's engine fixes, 2026-11-22: the doorway is a gap low in the wall between the rooms, the string stops at the walls, readings wrap onto two lines, and the notes of 720 and 730 end with what to do next. The brief's `rooms` row follows. Audit 3 started.
- Audit 3, 2026-11-22: every audit 2 fix holds. One fault from the fixes: after 730's Check the ribbon still moved, so a wrong ribbon could show Solved. Decided for every challenge of the three stories that takes one Check per draw: the figure freezes after the Check until Another one. Sent to the author.
- 730 freezes after its Check, 2026-11-22: every challenge of the story now ends its draw at the Check. Audit 4 started.
- Audit 4, 2026-11-22: the freeze holds on 720 and 730, and no page broke after the bench changed for `centimetres-and-metres`. One slip: 730's note said "1 clips" and joined a sum with a colon. Sent to the author, with a sweep of every note of both stories for the plural at 1.
- Audit 5, 2026-11-22: pass. The note holds at 1 clip and at several, and the three challenges solve in one Check the taught way. The story passes its audits and waits for its cover, the hesap release and the user's read.
- Cover from page 140, two children in a row with one on a box, made 2026-11-22.
- The one-Check lock moved into hesap's `kit/goal.js` (`checkState`, `lock`, `frozen`, `restCheck`, a goal's `once`, `final` and `prompts`), 2026-11-23, 361 tests: three families carried their own copy. Behaviour is unchanged, checked by a verifier pass over the nine challenges of the three stories.
- adopted for Winslow on 2026-12-05: the story as it stands is taken as agreed and reviewed
