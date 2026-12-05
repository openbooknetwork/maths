# Decisions of `centimetres-and-metres`

The state of each step of `agents/overseer.md`, and each decision with its reason.

## State

- Brief: drafted on 2026-11-22 from `specs/stories/centimetres-and-metres.md`. The user said "start with 10, 11, 12", which is leave to
  run every step without a stop, with each choice recorded here.

## Decisions

- `story.yaml` has `draft: true` until the story is built and read.
- Research: `research.md` from 27 sources read in files, 12 unread with each point covered by another source.
- Final brief, the research points, decided in the user's place:
  - 1 m = 100 cm and lengths in m and cm together stay, as Japan grade 2 and Eureka grade 2 teach. The reader reads
    a tape past 100 by counting in tens across the hundred, as Eureka does. Converting as a written rule across
    units is left to `converting-units`, as England Y4 and Y5 and US grade 4 place it.
  - The challenge on the tape draws 1 m 5 cm to 1 m 95 cm, so no number past 199 appears: numbers past 100 are
    taught in `hundreds-and-thousands`.
  - Millimetres and half centimetres stay out: England, Korea and the US bring mm a year later, and no source has
    half centimetres here. A length between marks is "a bit more than" or "nearly", as Drake advises, then rounded.
  - The centimetre comes before the metre: every source starts from the centimetre.
  - Measuring from a mark other than 0 stays: Germany places it in years 1 to 4. The ruler is built from centimetre
    blocks first, as Drake and Eureka advise, so the spaces are the units.
  - The metre's benchmark is a door handle's height, as Oak and Eureka give it. The long step stays for pacing.
  - The benchmarks are 1 cm, 10 cm and 1 m, as Oak and Bremen give them. The hand span is no benchmark, since no
    source gives it a length in cm, and it stays the unit that differs between people on the opening page.
  - Choosing the unit moves to `estimating`: Oak ties the choice to an estimate.
  - Comparing by numbers takes lengths in the same unit, as Oak does.
- Terms: `terms.md` written, 21 glossary rows and 13 rules. The hand span's row moved here from `comparing-lengths`.
- The brief takes the terms' words: "centimetre cube" for the blocks, "space" on a ruler, "to the nearest
  centimetre", "the length from the floor up to a door handle", "stride", "the better unit", "known length" and
  "strip". The glossary rules that left "standard unit" and cubes as units to this story are settled and cut.
- Engine design: the brief's "Engine" part, 2026-11-22: `measure/ruler` for every measuring figure, `measure/sort`
  for the cards sorted by the better unit, goals `draw-line`, `pull-tape` and `estimate-line`. It takes `line-up`'s
  names and drawings, and asks five additions of `line-up` that change none of its pages: a ruler drawing with
  `from`, `to`, edges and labels, the units `cube`, `hand-span-a`, `hand-span-b` and `stride` with exported row and
  snap functions, a hall up to 9 m, `stretch` of `cloth`, and the new kinds' drawings. The same engine author builds
  them with the `ruler` passes.
- Section plans: all four written, 2026-11-22. 010 has four pages, 020 six pages and challenge 710, 030 four pages,
  world pages 610 and 620 and challenge 720, 040 four pages, challenge 730 and the end page 810.
- Order check, decided in the user's place:
  - 010 drops page 130, the fingertip laid across a cube: 410 slides the fingernail and the hand along a strip as
    known lengths, the same action. 120's text gives the fingernail's width.
  - 240 keeps the subtraction 9 − 3 = 6 with counting on from 3 beside it, so a reader without `adding-within-20`
    follows by counting. `adding-within-20` stays out of the Needs, which are kept short.
  - The examples of 710 and 730 move outside what the challenges draw, as `agents/text.md` asks: a line 12 cm long
    from the 2 mark, and 19 cm on the strip.
  - Object kinds recur across sections, a feather on 230 and 420, a crayon on 120 and 250: each is its own example,
    with its own length and action.
  - 620 pulls cloth off a roll, the control of `comparing-lengths` 730, to a number on a tape: the purpose differs.
    610 pulls the tape as 310 does, on the world page of the long jump.
  - 430's school hall stays: `comparing-lengths` 620 is a hall at home with rugs, and 430 takes strides.
  - The plans' `new` fields go into the Engine part: `laid` with a segment's unit (110), `label` (140), `reading`
    with a third object in the tray (340), and the three hints of `pull-tape` (720).
  - The carpenter on 110 is written without a gendered pronoun.
- 610's tape: with `to: 200` and `pull: 20`, its end opens at 180 with the heel mark at 185, while the plan says it opens short of the mark. The engine author of the `metres` pass sets the start so the reader pulls the end to the mark.
- Engine step 3.1, `ruler` 010 `centimetres`, and step 2, the lens frame in `kit/lens.js`: built 2026-11-22 with 272 tests passing. `kit/format.js` gains `pluralOf`. The bench of `line-up` leaves room for one unit past the longest object. 010 is small and is verified together with 020.
- Engine step 3.2, `ruler` 020 with the goal `draw-line`: built 2026-11-22 with 280 tests passing. Two-digit numbers on a 15 cm ruler drop to 11px on a phone to stand apart. Steps 3.1 and 3.2 went to the verifier together. Step 3.3 started.
- Engine steps 3.1 and 3.2 verified 2026-11-22: faults. The newest mark on 210 jumped to the left edge after its pop, 140's written length took the bottle label's style, cubes covered the start line's name at wide widths, three lead lines named a fixed object, the broken ruler's notch cut the 3 on 240, and a line drawn leftward got a negative length. Sent back to the author.
- Engine step 3.3, `metres` with the goal `pull-tape`: built 2026-11-22, and the 3.1 and 3.2 faults fixed. 610 opens the tape with `pull: 10`, its end at 190 between the heel mark at 185 and the case at 200; its text follows at review. On a 390px phone the tape is about 1.4px a centimetre, and the lens reads it. Sent to the verifier. Step 3.4 started.
- Engine step 3.4, `estimating` with `measure/sort` and the goal `estimate-line`: built 2026-11-22. The whole story
  builds and checks. Sent to the verifier, and four section reviewers dispatched at once.
- Engine step 3.3 verified 2026-11-22: faults. A centimetre is 1.32px on a phone and a move under 6px is a tap, so
  small corrections could not be made; the tape's end snapped to 0 and blocked 192 to 199 cm; the lens's red line sat
  away from its tip; the numbers at the case's mouth were half hidden; the lens covered place 1; a class restyled a
  box of `comparing-lengths`. Sent back to the author, with a fine control for the tape to be chosen.
- 710 `draw-line` and 720 `pull-tape` take one Check per draw, as the challenges of `comparing-lengths` do, since their notes of too short and too long let a reader home in by trial. Every challenge of the story freezes its figure after the Check until Another one. Decided in the user's place, 2026-11-22.
- Reviews of `centimetres` and `metres` done 2026-11-22: all three pages of 010 changed, six of seven in 030. The plans follow: 610 opens with 10 cm out, its end at 190, and 120 says the cubes are drawn at whatever size fits the screen. Five figure faults sent to the author: 140's written length overflows the crayon, lens numbers overlap at the case, 610's lens opens empty and its board and heel mark are hard to see, and 620's roll is half off the stage.
- Review of `ruler` done 2026-11-22, six of seven pages changed. 710 counts 12 spaces from the 2 mark first and adds after. Sent to the author: 240 lets the leaf drop over the broken-off part, and tool pages keep a "Start line" label no text uses. 240's sentence on a leaf left of the 3 mark comes out once the engine stops the leaf there.
- Review of `estimating` done 2026-11-22, five of six pages changed. 410's reason against the hand span was false,
  since hands differ in width too: a known length helps you judge a length that you still give in centimetres. The
  plan follows. Sent to the author: the ruler of Measure and Check sits above the bench and off the strip's 0, 440's
  reading runs past the figure and its sorted card hides "Metres", and 730's Check with no line used up the Check.
- The text panel breaks "1 cm" and "1 m" across lines: a no-break space between a number and its unit goes into
  kitap at the generalizing step, so every book gets it.
- Engine step 3.4 verified 2026-11-22: faults. The 10 cm hand was drawn 10.5 cm wide, the hint said "1 fingernails", 430's tape lost its "7 m" on a phone, a Turkish string used a term with no entry, 410 wrote the strip's numbers twice, and the turned sort cards were too small for their text. 730 solved in one Check in 10 of 13 draws by eye. Sent back to the author.
- The engine faults of 3.3 and 3.4 and the reviewers' figure faults are fixed, 2026-11-22, 351 tests. The tape takes a fine control: a drag inside the lens moves its end 1 cm for every 21px. Its end snaps only onto a thing's left end. 710 and 720 take one Check per draw, and every challenge freezes after its Check. The reviewers of 020, 030 and 040 bring the texts in line, then audit 1.
- The texts of 020, 030 and 040 follow the engine, 2026-11-22: 330, 620 and 720 tell the reader to drag the end close and set it in the lens, 710 and 720 say one Check per length, 240 drops the leaf left of 3. Audit 1 started.
- Audit 1, 2026-11-22: faults. Decided in the user's place:
  - `adding-within-20` joins the story's Needs: 240 finds a length by subtracting within 20, and 710 adds within 20.
    Counting on stays beside both. 340's tens are the full rows of ten of `more-and-less`, and three-digit numbers
    to 200 stay as decided after the research.
  - 340 is dropped: `comparing-lengths` 340 teaches that the longer object needs more units and how much longer, and
    comparing centimetres was the same idea with a new unit. One sentence of 330 says the length with more
    centimetres is the longer.
  - 110 loses its Unit segment: your hand spans lie laid, and the reader lays the carpenter's. Switching units
    repeated `comparing-lengths` 350.
  - 420 locks the estimate at Measure and offers another feather, and its worked example takes another object: the
    reader could estimate after seeing the ruler, against Eureka's warning, and the text gave the figure's 13 cm.
  - 610 measures to the heel mark's edge nearest the board, as its text states. 430's hall has no tiles, which were
    units in `comparing-lengths` 620.
  - 730's hint counts from 0 for lengths under 5, 720's hint counts spaces, 120 writes "9 centimetres" in full
    before 140 brings in cm, 230's readouts count the reader's taps, and 250 gets a second object for "a bit more
    than".
  - Smaller: colons on 220, 250 and 320, 140's repeated bullet, 220's warning about the ruler's edge said of real
    rulers, and figure faults on 310, 320, 210 and the lens. 140 stays a page of its own, the sign's page.
- Audit 1's engine faults fixed 2026-11-22: 110 runs without the segment, 120 spells "9 centimetres" with `spell: true`, 230's readouts count the reader's taps, 250 links each object, 420 locks the estimate and offers another feather, 430's floor has boards, 610 reads the heel mark at its near edge, the hints of 720 and 730 count spaces and count from 0. The texts follow, then audit 2.
- Audit 1's fixes are in the texts, 2026-11-23, after a stop for the machine's power and a spend limit: 110 runs without the segment, 120 spells its length, 230 and 250 link the new readouts, 420 takes a spoon for its example, 430 and 730 follow their figures and hints, 610 reads the near edge. Audit 2 started.
- Audit 2, 2026-11-23: every audit 1 fix holds. Small faults sent back: 250's leaf could slide off the ruler and its end at 4.2 cm was too near the mark to see (it goes to 4.3 cm), 730's hint under 5 cm stated a fact, the lens dropped the number beside the mouth, and 420's example spoon clashed with 220's. 330 carries the comparison by numbers in one sentence, as decided when 340 was dropped.
- Audit 2's faults fixed 2026-11-23, 358 tests: the leaf is 4.3 cm and stops on the ruler, 730's short hint gives a step, the lens keeps the number beside the mouth, 420's example is a comb. Audit 3 started.
- Audit 3, 2026-11-23: audit 2's fixes hold, but the lens fix put the number at the case's mouth under the band, unreadable on 320, 330 and 720. Sent back to the author.
- The one-Check lock moved into hesap's `kit/goal.js` (`checkState`, `lock`, `frozen`, `restCheck`, a goal's `once`, `final` and `prompts`), 2026-11-23, 361 tests: three families carried their own copy. Behaviour is unchanged, checked by a verifier pass over the nine challenges of the three stories.
- Audit 4, 2026-11-23: pass. The lens reads the number at the case's mouth whole at every length tried, and 720 solves by the lens alone. Cover from page 220, a spoon on a ruler from the 1 mark to the 12 mark. The story passes its audits and waits for the hesap release and the user's read.
