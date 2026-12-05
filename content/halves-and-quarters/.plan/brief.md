# Halves and quarters

The brief of the story `halves-and-quarters`. `specs/stories/halves-and-quarters.md` was its rough map, `research.md`
holds what the sources say and `terms.md` the words the story gives its reader.

## Strategy

- **Subject:** equal parts. A whole cut into two or four equal parts gives halves and quarters, of a shape and of a
  set of objects.
- **Level:** beginner. The reader knows `counting`: one number for each object, how many, counting on and back.
- **At the end the reader can:** tell equal parts from unequal ones, cut a shape into halves and into quarters in
  more than one way, say and write one half, one quarter and three quarters, see that two halves or four quarters
  make the whole and that two quarters make a half, and find half and a quarter of a set by sharing it onto two or
  four plates.
- **Family and figure:** the family `parts`, which comes back from hesap's tag `prototypes`. A square, a rectangle
  or a circle that the reader cuts with cut lines they drag and turn, and shades by tapping its parts. A row of
  counters the reader shares onto two or four plates.
- **Interaction that suits the subject:** dragging a cut line until the parts are equal, turning a cut through the
  middle, shading parts, cutting each half again, dealing counters onto plates one at a time.
- **Exercises that suit the subject:** the engine draws a shape with unequal cuts and the reader makes four equal
  parts, draws a shape and a share and the reader shades it, or draws a set and a share and the reader puts it on a
  plate. Nothing shows whether the parts are equal or what share is shaded until the reader checks.

## What the story takes from earlier stories

The story teaches no earlier idea again. Counting the counters on a plate is counting, from `counting`, and needs no
recap page. It heads the fractions chain, so it follows no story, and `unit-fractions` follows it.

## Sections

Page folders take the numbers of the section's range, in tens. World pages and challenges sit after the sections,
in the ranges given.

### 010 `equal-parts` Equal parts

- **Pages:** 110 to 190. Opens the story at 110.
- **Needs:** nothing beyond counting.
- **Teaches:** a fair share gives each person a part of the same size. A whole cut into parts of the same size is
  cut into equal parts, and two cuts can make four equal parts or four unequal parts.
- **Hands on:** the whole, a part, a cut, the cut line, equal and unequal parts.
- **Arc:** the opening page is two people sharing one sandwich, where "fair" is an everyday word. No challenge.

### 020 `halves` Halves of a shape

- **Pages:** 210 to 290.
- **Needs:** equal parts.
- **Teaches:** one of two equal parts is one half. Once the word is in use, a page of its own shows how it is
  written, 1/2, a fraction whose bottom number says how many equal parts the whole is cut into and whose top number
  says how many of them are taken. Every straight cut through the middle of a square, a rectangle or a circle cuts
  it in half, and a cut through the middle of another shape, such as a triangle, can leave two unequal parts. Two
  halves together make the whole. A half of a bigger whole is bigger than a half of a smaller one.
- **Hands on:** one half, halves, cut in half, the middle, shading a part, the fraction 1/2.
- **Arc:** no world page and no challenge of its own.

### 030 `quarters` Quarters of a shape

- **Pages:** 310 to 390.
- **Needs:** halves of a shape.
- **Teaches:** one of four equal parts is one quarter, written 1/4, and three of them are three quarters, written
  3/4. A quarter is smaller than a half of the same whole, since more equal parts make smaller parts. Cutting each
  half in half gives four quarters, so two quarters make one half, said in words. A cross and two cuts from corner
  to corner both cut a square into quarters, and four strips cut a rectangle into quarters of another shape.
- **Hands on:** one quarter, quarters, three quarters, a half of a half, the fractions 1/4 and 3/4.
- **Arc:** the world page 620 is a garden bed split into four plots, in strips and then in a cross. Challenges 710
  and 720.

### 040 `half-of-a-set` Half of a set

- **Pages:** 410 to 490.
- **Needs:** one half, equal parts.
- **Teaches:** half of a set is the number of objects on one of two plates once the set is shared one at a time
  and both plates hold the same number. A set shares into halves when sharing it one at a time leaves none over.
- **Hands on:** a set, a plate, the tray, half of a number.
- **Arc:** no world page of its own.

### 050 `quarter-of-a-set` A quarter of a set

- **Pages:** 510 to 590. World page at 610. Challenge at 730. Ends the story at 810.
- **Needs:** half of a set, a half of a half.
- **Teaches:** a quarter of a set is the number on one of four plates once all four hold the same number. Halving a
  set and then halving each half gives its quarters.
- **Hands on:** nothing inside this story. The end page names `unit-fractions`, which follows, `telling-the-time`
  for half past and quarter past, and `turns-and-right-angles` for half and quarter turns.
- **Arc:** the world page 610 is a chocolate bar of eight pieces shared by two and then by four people. The
  challenge draws a set and a fraction, one half or one quarter, and combines the sections on sets.

### Challenges

- 710 draws a shape cut into four unequal parts, and the reader moves and turns the cuts until the parts are
  quarters.
- 720 draws a shape cut into 2, 4 or 8 equal parts and a fraction, one half, one quarter or three quarters, and the
  reader shades it.
- 730 draws a set of counters and a fraction, and the reader puts that many on a plate.

## Engine

The story takes two scenes. `parts/cut` draws every shape that is cut, and `counters/share` every set that is shared.

**What comes back of the prototype `parts`.** The family `parts` comes back from hesap's tag `prototypes` with one
scene, `cut`, built the way `counters`, `line` and `measure` are built today: an `index.mjs` whose schema lets every
field through to the scene, and per scene a `cut.mjs` (the Node half), `cut-model.js` (the opening state, the parts
and the link values, for the build and the browser), `cut-goals.js` (goals that draw their targets), `cut.js` and
`cut-figures.js` (the browser half), with `client.js` switching scenes through the kit's `scenes.js`. Two files come
back as they are. `fraction.js` holds exact fraction maths (`frac`, `gcd`, `simplest`, `compare`, `read`, `written`
and the rest), and `cut` reads the shaded part of a whole with it. `driver.js` holds the motions: a new cut sweeps
across its whole, a cut that goes pulls back, a shaded part pops and a reached goal cheers. It runs on today's motion
tracker unchanged. The prototype's scenes (`shade`, `fraction`, `equivalent`, `simplest`, `compare`, `add`, `mixed`,
`convert`, `between`) stay at the tag. Their fields `fractions` and `controls`, their fixed `targets`, their
numerator and denominator steppers and the TeX writers of `format.js` belong to later stories: `unit-fractions`
rebuilds `shade` and `fraction` on the layout above, and the bar and pie drawings of `figure.js` come back with them.
The prototype's strings stay too, since they say "numerator" and "denominator", which `terms.md` leaves to
`unit-fractions`.

**Why sharing is a scene of `counters`.** The objects shared are counters in a tray, carried by the kit's `move.js`
and set out by the `cluster` and tray drawings that `counters` already has. `sharing-and-grouping` and `remainders`
plan `counters/share` with the same tray and plates, adding Deal, Pack, bags and a leftover tray, and `equal-groups`
plans `counters/groups` with plates. One scene `counters/share` serves this story and those two. `parts` keeps
wholes that are cut: shapes here, and the bars, pies and number lines of the stories that follow. The row "`parts`
`share`" of `specs/hesap-for-beginner-stories.md` becomes `counters/share`.

The words added in this part: a **whole** is one shape on the figure. A **cut** is one cut line across it, set by
its `angle` and its `at`. The **parts** are the pieces the cuts leave. A cut **settles** when the reader lets go: it
glides to the nearest place the scene allows, and only then are its parts counted and compared.

What the sections draw and change, and what meets it:

| Section | The figure draws, the reader changes | Taken by |
|---|---|---|
| 010 `equal-parts` | a square sandwich with one cut near its left edge that the reader slides across (110), a rectangle with one cut slid until the two parts are equal, one part turned over onto the other to see whether it covers it exactly, a square with two cuts that make four equal or four unequal parts | `cut`: `look: sandwich`, `wholes`, `cuts` with `move: slide` and `free`, `fit`, the links `parts` and `equal` |
| 020 `halves` | a shape cut in two, one part shaded by a tap and named "one half", the written 1/2 beside it whose bottom number lights the parts and whose top number the shaded part, a cut turned round the middle of a square, a rectangle or a circle, a triangle whose cut through the middle can leave two unequal parts, two halves shaded to fill the whole, a half of a big square beside a half of a small one | `cut`: `tap: shade`, `move: turn`, `middle`, the shape segment, `triangle`, two `wholes` with `size`, `written`, the links `shaded`, `name`, `fraction`, `top`, `bottom` and `compare` |
| 030 `quarters` | a shape cut in four, one and three parts shaded, 1/4 and 3/4, a square in halves beside a square in quarters, each half cut in half again by a button, two cuts turned into a cross and then from corner to corner, a rectangle in four strips, the garden bed with fences moved into strips and then a cross (620), the challenges 710 and 720 | `cut`: `halve`, cuts at `corners-1` and `corners-2`, `look: garden`, the goals `cut-quarters` and `shade-fraction` |
| 040 `half-of-a-set` | counters in a tray shared onto two plates one at a time by tap or drag, the count on each plate and whether both hold the same number, the number of counters changed with a stepper from 2 to 20 and a counter left over, the counters of the two plates paired by lines, the line 1/2 of 8 = 4 | `share`: `n`, `plates`, `pair: auto`, `written`, the links `plate-<k>`, `tray`, `same`, `over`, `whole`, `written` and `reading` |
| 050 `quarter-of-a-set` | twelve counters shared onto four plates, sixteen counters on two plates that are then each halved onto two small plates, the chocolate bar of eight pieces shared by two and then four people (610), the challenge 730, and the end page 810 with the square from the opening cut into quarters to shade | `share`: `plates: 4`, `halve`, `look: chocolate`, the plates segment, the goal `fraction-of-set`. The end page takes `cut` as 030 leaves it. |

### parts/cut (`new`)
Draws: one or two wholes, each a square, a rectangle, a circle or a triangle drawn to scale, with the cut lines across
them. The reader slides and turns the cuts that move, taps parts to shade them, turns one part over onto the other,
and cuts each part in half again. Used by: `equal-parts`, `halves`, `quarters`, and the end page of
`quarter-of-a-set`.

How a cut moves. A cut is a straight line across its whole, drawn a little past the edge at both ends, with a 44px
grip along its length. A cut that turns has a round 44px knob at each end, outside the whole. Dragging the line
slides it across without turning it. Dragging a knob turns the line round the middle of its own length inside the
whole, or round the middle of the whole for `move: turn`. While the finger moves the line follows it, and when it
lets go the cut settles: `at` on a whole eighth and `angle` on a whole multiple of 15° or on the angle of a cut from
corner to corner of the whole, whichever is nearest. The parts, the links and the goal update once the cut has
settled. By keys, the line and its knob are two stops: arrow keys on the line slide it one eighth, and on the knob
turn it 15°, with `stopPropagation`.

The parts are worked out by cutting the whole with each cut in turn, the circle taken as a polygon of many sides, so
one rule serves every shape. Parts are equal when every part's area lies within 1% of every other's, which the
settling makes exact enough: the nearest unequal parts a settled cut can make differ by far more.

| Field | Values | Draws and does |
|---|---|---|
| `look` | `shapes` (default), `sandwich`, `garden` | `shapes`: plain shapes on the paper, the cuts drawn in ink. `sandwich`: one square slice of bread with its crust, for 110, each cut a knife's cut. `garden`: a rectangular bed of soil on grass, seen from above, for 620, each cut a low fence and each part a plot. A fence that lies beside the bed waits on the grass. |
| `wholes` | a list of 1 or 2 wholes, keys below | The wholes, side by side on a wide stage and one above the other on a phone when that draws them larger. Two wholes keep one scale, so a bigger whole looks bigger. |
| `tap` | `shade` | A tap on a part, or Enter or Space on it, shades it, and a second tap clears it. A shaded part is filled with the accent and hatched, so it differs from a clear part by more than colour. A finger dragged across parts shades each part it crosses, as the prototype's `shade` did. |
| `middle` | `true`, `false` (default) | A dot at the middle of each whole: the centre of a square, a rectangle or a circle, and for a triangle the point where its three lines from a corner to the middle of the opposite side meet. The same meaning as `middle` of `line`: the figure marks the middle. |
| `fit` | `true`, `false` (default) | A button "Turn one part over" turns the part on the right of the cut (below it, for a cut across) half a turn round the middle of the whole, so it lies on the other part, and shows what sticks out past it, or what it leaves bare, outlined and hatched. Equal parts cover each other exactly, as the terms define equal. The button then reads "Put the part back". Moving the cut puts the part back first. The turn glides under motion and jumps under reduced motion. |
| `halve` | `true`, `strips` | A button "Cut each part in half" adds the cuts that halve each part, which sweep in. `true`: one new cut through the middle at a right angle to the first, so halves become quarters in a cross. `strips`: a cut through the middle of each part along the first cut, so a rectangle in halves becomes four strips. A shaded part leaves both its halves shaded. The button then reads "Take the new cuts away", which merges the parts again, a merged part shaded only where both its halves were. |
| `written` | `true`, `false` (default) | The fraction of the shaded parts written beside each whole, the top number over a short line over the bottom number, drawn by the kit's written fraction (see the build order). It writes 1/2, 1/4 or 3/4 when the parts are equal and 1, 1 or 3 of 2, 4 or 4 are shaded. For two quarters and for the whole it writes the words of `name`, as the terms keep 2/4, 2/2 and 4/4 out. A link to `top` lights the top number with the shaded parts, and a link to `bottom` lights the bottom number with every part. Nothing shaded, or unequal parts, leave it empty. |
| `readout` | a list of link ids | Chips in the panel. |
| `challenge` | the goals `cut-quarters` and `shade-fraction` | The goals below. |

Each entry of `wholes` takes these keys:

| Key | Values | Draws and does |
|---|---|---|
| `shape` | `square`, `rectangle`, `circle`, `triangle`, or `{ segment: [...], start }` with some of them | The whole. The triangle has its base along the bottom and its top corner above the middle of the base, as wide as it is high. The segment, named "Shape", switches the whole and keeps its cuts where they are, so one page turns a cut through the middle of three shapes. |
| `size` | a whole number from 2 to 8, or `[width, height]` for a rectangle (default 6, and `[8, 4]` for a rectangle) | The side of a square, the width across a circle, the base and the height of a triangle, in units the figure does not show. It matters between two wholes, as a big square of 6 beside a small one of 4. |
| `cuts` | a list of up to 4 cuts, keys below (default none) | The cut lines across the whole. A whole with no cuts is one part. |
| `id` | a word (default the shape) | Names the whole in the links of a page with two wholes, as `fraction-circle`. Two wholes of one shape take ids, such as `big` and `small`. |

Each entry of `cuts` takes these keys:

| Key | Values | Draws and does |
|---|---|---|
| `angle` | degrees from 0 to 179 (default 0), `corners-1`, `corners-2` | How the cut lies. 0 runs up and down, 90 across, and the angle turns clockwise from up and down. `corners-1` runs from the top left corner to the bottom right one, and `corners-2` from the top right corner to the bottom left one, for a square or a rectangle. |
| `at` | whole eighths, from −5 to 5 (default 0) | How far the cut lies from the middle of the whole, in eighths of its longest side (of its width across, for a circle), to the right, or down for a cut across. 0 goes through the middle. A cut whose line misses the whole lies beside it, cuts nothing, and waits, as the spare fence of the garden. |
| `move` | `fixed` (default), `slide`, `turn`, `free` | `fixed`: the cut stays. `slide`: dragging moves it across and keeps its angle. `turn`: it stays through the middle of the whole and the knobs turn it. `free`: it slides and turns. |

A text links a whole's values. On a page with two wholes every link of a whole ends in the whole's id, as
`fraction-small`.

| Link id | Reads |
|---|---|
| `parts` | The number of parts the cuts leave, "2". |
| `equal` | "equal" when the parts are equal and "unequal" when they are not. A dash for a whole with one part. |
| `shaded` | The number of shaded parts, "1". |
| `name` | The shaded parts in words when the parts are equal: "one half", "one quarter", "two quarters", "three quarters" or "the whole". A dash when nothing is shaded, when the parts are unequal, and for other shadings, such as 3 of 8 parts. |
| `fraction` | The same written as a fraction where it is 1/2, 1/4 or 3/4, set as a formula in the text, and in the words of `name` otherwise. |
| `top`, `bottom` | The top and the bottom number of the written fraction, "1" and "2", on a page with `written`. A dash while it writes words or nothing. |
| `compare` | On a page with two wholes, the shaded parts of the first whole against those of the second: "bigger", "smaller" or "the same size". A dash while either has nothing shaded. |

The readouts are named "Parts" for `parts` (in the garden "Plots"), "The parts are" for `equal` (in the garden "The
plots are"), "Shaded parts" for `shaded`, "Shaded" for `name` and `fraction`, and "Shaded part on the left" for
`compare` (on a phone "Shaded part on top"). `top` and `bottom` take no readout, since the figure writes them.

| Goal | Draws | Reached |
|---|---|---|
| `cut-quarters` | A shape from `shapes` (some of `square`, `rectangle`, `circle`, default all), a square of side 4 to 8 or a rectangle of two different sides from 3 to 8, and two cuts with `move: free` at places and angles that leave 3 or 4 unequal parts. The goal line: "Slide and turn the two cuts until they cut the circle into quarters, then press Check." | On Check, when the two cuts leave 4 equal parts, in a cross, from corner to corner, or any other way. The notes: "The two cuts make 3 parts, and quarters are 4 equal parts." and "The 4 parts are not all the same size." The hint: "First slide each cut until it goes through the middle. Then turn one cut up and down and the other across, so that they make a cross." |
| `shade-fraction` | A shape from `shapes` (some of `square`, `rectangle`, `circle`), a cutting into a number of equal parts from `parts` (some of 2, 4, 8) drawn from the shape's fixed cuttings (halves by one cut through the middle, quarters in a cross, from corner to corner or in strips, eighths in a cross with both corner cuts or in two rows of four strips), and a fraction from `fractions` (some of `one-half`, `one-quarter`, `three-quarters`) whose bottom number the parts can make. Nothing is shaded. The goal line: "Shade three quarters of the circle, then press Check." | On Check, when the shaded parts cover the drawn fraction of the whole. The notes: "The shaded parts cover less than three quarters of the circle." and "... more than ...". The hint, for three quarters of 8 parts: "8 equal parts make 4 quarters, with 2 parts in each quarter. Shade the parts of 3 quarters." |

Fields that go together:
- `tap: shade` takes fixed cuts and `look: shapes`. `written` and `compare` take `tap: shade`.
- `fit` takes one whole, a square, a rectangle or a circle, with one cut, and leaves `tap` out.
- `halve` takes one whole with one fixed cut at `at: 0`. `halve: strips` takes a square or a rectangle.
- A shape segment takes one whole, and its cuts leave out `corners-1` and `corners-2`, since a circle and a triangle
  have no such corners.
- `move: turn` takes `at: 0`. A whole has at most 3 cuts that move, so their knobs stay apart on a phone.
- `sandwich` takes one square whole. `garden` takes one rectangle whole with cuts that move, and leaves `tap` out.
- Two wholes leave out the segment, `fit` and `halve`.
- A challenge page names its goal alone with its ranges, since the goal draws the whole and its cuts, and offers no
  link and no readout. Both goals show a Check button.

The family's overview, shown where the story has no cover, is a square cut in a cross with one quarter shaded. The
line under the story's title reads "Slide and turn the cut lines and watch the parts." on a page with cuts that move,
"Tap the parts to shade them." on a page with `tap`, and for a challenge how its goal is reached.

### counters/share (`new`)
Draws: a tray of counters above a row of 2 or 4 plates, as `sharing-and-grouping` plans its pile above plates. The
reader shares the counters onto the plates one at a time: a tap on a counter in the tray puts it on the next plate in
turn, and a drag puts it on any plate. A small arrow under the plate whose turn is next shows the turn, which moves
on after each counter. A tap on a counter on a plate sends it back to the tray, and a drag carries it to another
plate. Counters on a plate sit in the short rows of `cluster`, and a counter that arrives glides there and pops. Used
by: `half-of-a-set` and `quarter-of-a-set`.

When the tray holds fewer counters than there are plates and every plate holds the same number, a tap on the tray
gives a counter a short shake and leaves it there, since it cannot go to every plate. It is left over, as the terms
say, and a drag still carries it.

| Field | Values | Draws and does |
|---|---|---|
| `look` | `tray` (default), `chocolate` | `tray`: the counters lie in a tray, as `look: tray` of `count`. `chocolate`: a bar of chocolate in its open wrapper, for 610, its pieces in two rows, each piece a counter drawn as a square of chocolate. A piece that leaves leaves its place in the bar empty, and a piece sent back goes to its own place. |
| `n` | a whole number from 2 to 20, or `{ stepper: [lo, hi], start }` | The counters in the tray as the page opens, as `n` of `count`. The stepper, named "Counters", puts every counter back in the tray at each press. `chocolate` takes 8 or 12. |
| `plates` | 2, 4, or `{ segment: [2, 4], start }` | The plates. The segment, named "Plates", puts every counter back in the tray when the reader switches it. |
| `halve` | `true`, `false` (default) | A button "Halve each plate" sets two small plates under each plate, joined to it by a line. The counters stay on their plate until the reader moves them: a tap on a counter on a plate puts it on the next small plate under it in turn, and a tap on a counter on a small plate sends it back up. The button then reads "Take the small plates away", which sends the counters of the small plates back to their plate. The same meaning as `halve` of `parts/cut`: each part is halved. |
| `pair` | `auto` | The counters of the two plates stand in two columns facing each other, and a line joins the first counter of one plate to the first of the other, and on, as `pair: auto` of `match` pairs two rows. A counter with no partner stands alone at the foot of its column. |
| `written` | `true`, `false` (default) | The line under the plates, "1/2 of 8 = 4" with two plates and "1/4 of 12 = 3" with four plates or four small plates, the fraction drawn by the kit's written fraction and the line by the kit's written line. It writes its answer once the tray is empty and every plate holds the same number, and stays open, "1/2 of 8", before that. |
| `readout` | a list of link ids | Chips in the panel. |
| `challenge` | the goal `fraction-of-set` | The goal below. |

| Link id | Reads |
|---|---|
| `plate-1` to `plate-4` | The counters on each plate, "4", as many as the page has plates. |
| `plate-1a`, `plate-1b`, `plate-2a`, `plate-2b` | On a page with `halve`, the counters on the small plates under plates 1 and 2, a dash before the button is pressed. |
| `tray` | The counters in the tray, "0". |
| `whole` | All the counters of the set, in the tray and on the plates, "8", as `whole` of `bonds`. |
| `same` | "the same number" when every plate holds the same number and "different numbers" when they do not, comparing the small plates once they are set out. A dash while every plate is empty. |
| `over` | The counters left over: those in the tray once it holds fewer than there are plates and every plate holds the same number, "1" or "0". A dash while sharing goes on. |
| `written`, `reading` | The line of `written`, "1/2 of 8 = 4", and the line in words, "one half of 8 is 4". |

The readouts are named "Plate 1" to "Plate 4", "Plate 1, left" to "Plate 2, right" for the small plates, "Tray" (on
the chocolate look "Wrapper"), "Counters" for `whole`, "The plates hold" for `same` and "Left over" for `over`.

| Goal | Draws | Reached |
|---|---|---|
| `fraction-of-set` | A fraction from `fractions` (some of `one-half`, `one-quarter`) and a number from `n: [lo, hi]` (4 to 20 in the brief) that it shares with none left over, so a multiple of 2 for one half and of 4 for one quarter. Every counter starts in the tray, and the page has the plates segment of 2 and 4, starting on 2. The goal line: "Find one quarter of the 12 counters by sharing them onto plates, then press Check." | On Check, when there are as many plates as the fraction's bottom number, the tray is empty and every plate holds the same number. The notes: "There are still counters in the tray.", "The plates do not hold the same number." and "One quarter is one of 4 equal parts. How many plates do you need?" The hint: "Set out 4 plates. Then put the counters on them one at a time, one to each plate in turn, until the tray is empty." |

Fields that go together:
- `pair: auto` takes `plates: 2` and leaves `halve` out.
- `halve` takes `plates: 2` as a number.
- `chocolate` takes `n` as 8 or 12.
- A challenge page names its goal alone with its ranges and offers no link and no readout.

The line under the story's title reads "Tap or drag the counters onto the plates." and, for the challenge, how its
goal is reached.

### Kit changes
Both families write a fraction, so the drawing goes into the kit. The kit's existing names stay as they are.
- `src/kit/fraction.js`, new: `writtenFraction`, an SVG group of a top number, a short line and a bottom number,
  each number carrying a link id that `light` marks, as `writtenLine` does. `fractionName(n, d, T)` gives the words
  "one half", "one quarter", "two quarters", "three quarters" and "the whole" from new kit strings
  `hesap_fraction-one-half` and the rest. `parts/cut` takes both for `written` and `name`, and `counters/share` the
  drawing for its line.
- `src/kit/written.js`, one new kind of line beside the existing ones: a fraction of a number, `{ part: { n, d }, of,
  open }`, written "1/2 of 8 = 4" and open "1/2 of 8", read "one half of 8 is 4" through new strings
  `hesap_written-of` and `hesap_written-of-open`. `words`, `parts`, `reading` and `writtenLine` learn the new kind,
  and their present lines read as they do now.

### Fields the section plans added
Each plan's Contract holds the detail.

| Field or rule | Section | Draws and does |
|---|---|---|
| One Check for each draw | 030, 050 | `cut-quarters`, `shade-fraction` and `fraction-of-set` rest Check after one press until Another one. A change clears the tick or the note. |
| Notes in the reader's numbers | 030, 050 | "The two cuts make 3 parts, and quarters are 4 equal parts.", "The 5 shaded parts cover less than three quarters of the circle.", "You shared the 12 counters onto 2 plates, so each plate holds one half. One quarter is one of 4 equal parts.", "3 counters are still in the tray. Every counter goes onto a plate.", "The plates hold 4, 3, 3 and 2 counters. Each plate holds the same number in a quarter." |
| `cut-quarters` off the middle | 030, challenge 710 | The draw puts both cuts at an `at` other than 0. |
| `shade-fraction` hints | 030, challenge 720 | A hint for each number of parts and each fraction. |
| `fraction-of-set` segment start | 050, challenge 730 | "Plates" starts on 2 or 4 at random, apart from the fraction. |
| `on` | 050, page 510 | `on: [4, 0, 0, 0]` sets the counters on each plate as the page opens. They count toward `n`, so the tray starts with the rest. It takes `plates` as a number and leaves out `halve`, `pair` and a challenge. |
| The turn arrow | 040, 050 | A tapped tray counter goes to the plate with the fewest counters, the leftmost when plates tie. From empty plates this is the next plate in turn. |

### Build order
1. The kit changes, as new files and new exports, after the `measure` author's kit work is in (it moved `move.js`
   and added `lens.js`). They are small and both scenes take them.
2. `parts/cut`, section by section: 010 brings the family back (`index.mjs`, `client.js`, `client.css`, the strings,
   `fraction.js` and `driver.js` from the tag, the entry in `src/families.mjs`) with the shapes, the cuts that move,
   `fit`, `sandwich` and the links `parts` and `equal`. 020 adds `tap`, `middle`, the triangle, the shape segment,
   two wholes, `written` and its links. 030 adds `halve`, the corner cuts and `garden`. The goals `cut-quarters` and
   `shade-fraction` follow when the challenges are dispatched.
3. `counters/share`, section by section: 040 brings the tray, the plates, sharing by tap and drag, `n`, `pair`,
   `written` and the links. 050 adds four plates, `halve`, `chocolate` and the plates segment, and the goal
   `fraction-of-set` follows with the challenges.

Steps 2 and 3 share no code beyond the kit and can be built side by side by two engine authors, one per family. The
end page 810 of `quarter-of-a-set` takes `parts/cut` as 030 leaves it and needs no engine work of its own.
