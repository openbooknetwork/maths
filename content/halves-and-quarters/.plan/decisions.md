# Decisions of `halves-and-quarters`

The state of each step of `agents/overseer.md`, and each decision with its reason.

## State

- Brief: drafted on 2026-11-22 from `specs/stories/halves-and-quarters.md`. The user said "start with 10, 11, 12", which is leave to
  run every step without a stop, with each choice recorded here.

## Decisions

- `story.yaml` has `draft: true` until the story is built and read.
- Research: `research.md` read in files, 10 unread with every section covered by the files read.
- Terms: `terms.md` written, 18 glossary rows and 12 rules.
- Final brief, decided in the user's place:
  - The written forms 1/2, 1/4 and 3/4 stay, each after its word is in use, as England and Japan write them at this
    level and Oak and NCETM order them. 2/4 stays out, and two quarters make a half in words, as Oak advises.
  - Thirds stay for `unit-fractions`: England Y1 and US grade 1 teach halves and quarters alone.
  - Quarters of a shape come before half of a set, as every source orders them. Sets stay, as England and Japan
    teach them.
  - 020 says the cut through the middle halves a square, a rectangle and a circle, and shows a triangle where it
    fails: Oak names the belief that any middle line halves as an error.
  - 030 adds that a quarter is smaller than a half (US 1.G.A.3), and 020 that a half depends on its whole (Japan
    grade 2).
  - Quarters inside one shape are alike, as NCETM keeps them at first. The strips and the cross give quarters of
    different shapes in two cuttings of the same bed, as US 2.G.A.3 teaches.
  - The coined words "cut line", "plate" and "tray" stay: the figure needs a name for each, and no source has one.
  - 040 says "shared one at a time" and leaves out "pair up", since `pair (objects)` is joined by a line.
  - "A cut from corner to corner" stands for a diagonal, the chocolate bar has eight pieces, and challenges name the
    fraction they ask for, as the terms decide.
  - The glossary rules on "whole" and "equal" gain this story's senses: "whole" of a number is said in
    `number-bonds`, and "equal" covers parts.
- Engine design: the brief's "Engine" part, 2026-11-22, after the user restarted the architect they had stopped by
  mistake. `parts/cut` for every shape figure, with the goals `cut-quarters` and `shade-fraction`, and
  `counters/share` for the sets, with the goal `fraction-of-set`. `fraction.js` and `driver.js` come back from the
  tag `prototypes` as they are, and the rest is rebuilt on today's kit. Sharing sits in `counters`, since its objects
  are counters and `sharing-and-grouping` and `remainders` plan the same scene. Two kit additions, `kit/fraction.js`
  and a written line "1/2 of 8 = 4", come first.
- 730 takes the architect's goal: the reader picks 2 or 4 plates and shares the set, and the goal holds when the
  plates match the fraction's bottom number, the tray is empty and every plate holds the same number. Like the
  challenges of `comparing-lengths`, it takes one Check for each draw, so picking the plates by trial costs a draw.
- Two quarters and the whole are written in words, "two quarters" and "the whole", since the terms keep 2/4, 2/2
  and 4/4 out.
- Section plans: all five written, 2026-11-22. 010 has three pages, 020 five, 030 five with world page 620 and
  challenges 710 and 720, 040 three, 050 two with world page 610, challenge 730 and the end page 810.
- Order check, decided in the user's place:
  - 510 opens on someone's wrong quarter, 4 of 12 counters on plate 1, and the reader puts it right: it was 410 with
    four plates, and the change meets Oak's named mistake of taking 4 for a quarter.
  - 610 keeps the bar of 8 pieces the brief and terms fix. Its text says a quarter is 2 pieces and 4 is the number of
    friends, so the match of 4 with the plates is the point it makes.
  - The tray comes in on 410, where the figure first draws it. Its glossary row now names `half-of-a-set`.
  - 040 draws pair lines on 430, so "left over" keeps the glossary's sense.
  - 220 and 230 both turn a cut round the middle, and stay two pages: the figure answers differently, equal at every
    angle on 220 and equal at one angle alone on the triangle of 230, which is Oak's named error.
  - 810 repeats 330's shading on the opening's square: it is the end page.
  - 520 takes 20 counters over the brief's 16, since a quarter of 16 is 4, the number of plates.
  - The plans' `new` parts go into the Engine part under "Fields the section plans added".
- Pages written for all five sections, 2026-11-22. 230's text says most cuts through the triangle's middle leave unequal parts: two slanted halving lines lie at about 56.3° and 123.7°, where the cut does not settle. 250's readout gets one name on every device from the engine author.
- 350 has the same readout as 250, "Shaded part on the left" or "on top" by device: one name for both comes from the engine author. 710's text keeps the plan's sentence that a rectangle cut from corner to corner gives four equal parts; the reviewer adds the reason if the page needs it.
- Engine `counters/share` 040 `half-of-a-set`: built 2026-11-22 on the kit's written line, and sent to the verifier. Turkish strings wait for "plate (figure)" and "left over" in `i18n/terms/tr.yaml`. Step 050 started.
- Engine `counters/share` 040 verified 2026-11-22: faults. The arrow's tween threw after fast taps, and the kit's written line left too wide a gap after the stacked 1/2. Sent back with 050, the gap to the `parts` author who owns the kit change. Sizes hold on a phone: 20 counters are 22px and each plate 63x261px.
- Engine `parts/cut` 010 to 030 and both kit changes: built 2026-11-22 with 338 tests passing, and sent to the verifier. Two wholes are named A and B above them, and the compare readout is "The shaded part of A is", so 250 and 350 say A and B. The goals of 710 and 720 started.
- Engine `counters/share` 050 with the goal `fraction-of-set`: built 2026-11-22 with 342 tests passing, and the 040 faults fixed. Plates are sized round a fair share plus one counter, so counters stay 18px or more and plates 56px or more on a phone. Sent to the verifier.
- Goals `cut-quarters` and `shade-fraction`: built 2026-11-22 with 342 tests passing, one Check per draw, notes in the reader's numbers. The whole story builds and checks. The kit's written line now measures its drawn text for the gap after a stacked fraction. Review: five section reviewers dispatched at once with the two verifiers.
- Review of `quarter-of-a-set` done 2026-11-22, four pages changed. 610 drops its restatement that the 4 in 1/4 counts the plates, since 510 makes that point, and keeps that a quarter of the bar is 2 pieces. 810's square is off centre on a phone, sent to the engine author.
- Review of `equal-parts` done 2026-11-22, all three pages changed. The plan's claim that a cut one eighth off the middle is hard to judge by eye is dropped: cuts settle on eighths, so the nearest unequal parts are 3 against 5, plain to see.
- Review of `half-of-a-set` done 2026-11-22, all three pages changed, 420 cut to 395 words and 430 to 391. Its
  reviewer notes that 430's plates are tall rounded columns where the glossary calls a plate round: the glossary row
  is loosened at the next terms pass, since the pairing needs columns.
- Engine `parts/cut` 010 to 030 verified 2026-11-22: faults. Arrow keys could not turn a cut anticlockwise past 0°,
  a fence at the edge lay past the grass, `halve: strips` made unequal strips on some rectangles, hues were hard
  coded, fence knobs overlapped on a phone, and the compare readout's words read wrongly aloud. Sent back to the
  author. Two stray symlinks an agent left in hesap and in `node_modules` are removed.
- Every challenge of the story freezes its figure after its one Check until Another one, so the tick or the note matches the figure: the rule now holds for the challenges of all three stories. Decided in the user's place, 2026-11-22.
- Engine `counters/share` 050 verified 2026-11-22: faults. 730's note on the wrong plates could claim a quarter on each plate when the share was uneven or empty, the one-Check lock had no test, a class lacked the family's prefix, and Another one could repeat a task. Sent back to the author. 730 solved in one Check over 24 draws done the right way.
- Review of `halves` done 2026-11-22, all five pages changed. 230 gives the triangle's middle as 2 squares up from the bottom edge, since thirds are not taught here. 250 names the compare readout "A's shading is", as the engine now writes it.
- `parts/cut` faults fixed 2026-11-22, 350 tests: keys wrap a turn past 0°, the grass holds every fence, strips cut at each part's exact middle, hues are family tokens, a press takes the nearest cut where fences crowd, 710 and 720 freeze after their Check. The compare readout reads "A's shading is" with "bigger than B's" and its forms. One verifier pass checks these, the goals and the share fixes together once the share author reports.
- Review of `quarters` done 2026-11-22, all eight pages changed. 710 says the corner cuts of a square only, since the triangles of a rectangle look unequal and no reason fits here. 620's worked case measures the bed in paces, an everyday word with no glossary sense, as "step" stays with the number line. The texts give no place for the written fraction, which sits under the whole on a phone. All five sections are reviewed.
- `counters/share` faults fixed 2026-11-22, 351 tests: the plates note says only what holds, `verdict` and `frozen` are pure and tested, the stray class is gone, and Another one draws a new fraction or number. Verifier pass 2 over both families and audit 1 dispatched at once.
- Engine verifier pass 2, 2026-11-22: no fault blocks the story. The taught way solved 710, 720 and 730 in one Check on every draw played, and the freeze held. Small points sent to the authors: 730's status line was blank, the frozen segment and arrow looked live, 720's one-half hints ended on a fact, and the cut ran close to the fraction on a phone. 240 and 810 say "next to" and "beside" for a fraction a phone writes under the shape: fixed with the audit's text faults.
- Audit 1, 2026-11-22: faults. Decided in the user's place:
  - 230: three cuts through a triangle's middle halve it, one from each corner to the middle of the opposite side.
    The cut settles on those lines too, and the text teaches them and drops the counts of squares the figure does not
    show.
  - 730 gets an answer stepper, "One half of 14 is", and holds when it shows the drawn fraction of the set: the
    plates alone made the tick a choice of 2 or 4, and the reader never found the number. The plates stay the tool.
  - 610's bar takes 12 pieces, half 6 and quarter 3: with 8 the half and the quarter swapped answers with the plates.
    The quarter of 12 repeats 510's, on a world page that also finds the half.
  - Cut lines stay inside the figure on a phone, 710's note says which way a cut is off, and 720's hints name the
    number of parts to shade.
  - 220 says turning one part over, as 120 does, since half turns come in `turns-and-right-angles`. 340 drops its
    bullet on turning a cross, which had no reason. 120, 130 and 520 tell their examples and definitions in the
    idea's words, and 240 and 810 leave out where the fraction stands.
  - 350 keeps quarters of different shapes with its argument in the text: US 2.G.A.3 teaches them, and the brief
    has them.
- Audit 1's `parts` faults fixed, 2026-11-22, 353 tests: the triangle's cut settles on its three corner-to-midpoint lines and keys step to every settling angle, cuts stay inside the figure on a phone, 710's notes say which way a cut is off, and 720's hints name the number of parts. 230, 710 and 720 follow in their texts.
- 730's answer stepper built 2026-11-22, 353 tests: the goal holds when the stepper shows the fraction of the set, and a wrong answer points to sharing onto plates. 610 and 730 follow in their page files and texts.
- Audit 1's fixes are in the texts, 2026-11-22: 230 teaches the three halving cuts of the triangle, 610 shares a bar of 12, 730 asks for the number. Audit 2 started.
- Audit 2, 2026-11-22: most audit 1 fixes hold. Decided in the user's place:
  - The button is "Turn one part round", and 120 and 220 say turning a part round without lifting it over: the
    engine turns the part in the plane, and a part of a square cut on a slant fits the other turned round, not over.
  - 230 keeps the reason for the up-and-down cut, whose parts are mirror images, and lets the readout show the two
    corner cuts: equal bases and one height are beyond a counting reader.
  - 510 shares until the tray is empty: all four plates hold the same number after every round.
  - 730's note says "less than" or "more than", and its stepper starts on 1.
  - 710 and 720 keep their figure clear of the text card when a hint or note opens, 120 rests its button with one
    part, and 710's note on a tilted cross says to turn one cut up and down and one across.
- Audit 2's fixes are in, 2026-11-23, 357 tests: the button reads "Turn one part round", hints and notes no longer push the figure under the text card, 710's shape is larger, a cut stops 1 unit past its whole, 120 rests its button with one part. Audit 3 started.
- Audit 3, 2026-11-23: every audit 2 fix holds. 720 could draw a rectangle cut corner to corner, which the story teaches only for a square: the rectangle loses that cutting at 4 parts. 710's Check sat below the panel's fold with the hint and a note open on a phone. Sent to the author. 230's corner cuts resting on the readout stays, as decided in audit 2.
- Audit 4, 2026-11-23: pass. 720 cuts only a square corner to corner into 4, and 710 keeps Check in view with the
  hint and a note open. Cover from page 610, a bar of 12 pieces above two plates. The story passes its audits and
  waits for the hesap release and the user's read.
- The one-Check lock moved into hesap's `kit/goal.js` (`checkState`, `lock`, `frozen`, `restCheck`, a goal's `once`, `final` and `prompts`), 2026-11-23, 361 tests: three families carried their own copy. Behaviour is unchanged, checked by a verifier pass over the nine challenges of the three stories.
