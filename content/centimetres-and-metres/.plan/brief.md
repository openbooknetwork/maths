# Centimetres and metres

The brief of the story `centimetres-and-metres`. `specs/stories/centimetres-and-metres.md` was its rough map,
`research.md` holds what the sources say and `terms.md` the words the story gives its reader.

## Strategy

- **Subject:** standard units of length. The centimetre and the metre, measuring with a ruler and a tape, and
  estimating a length.
- **Level:** beginner. The reader knows `comparing-lengths`: comparing lengths side by side and with a string,
  measuring as a count of equal units laid end to end, and why everyone needs the same unit. The reader knows
  `number-line`: numbers as marks in order with equal gaps. The reader knows `adding-within-20`: adding and
  subtracting within 20, which page 240 uses to find a length from two marks and challenge 710 to find where a
  line ends.
- **At the end the reader can:** measure a length in centimetres with a ruler from 0 and from another mark, give a
  length to the nearest centimetre, read a length in metres and centimetres, say that 100 centimetres make a metre,
  choose the better unit for a length, estimate a length from lengths they know and check it, and compare two
  lengths by their numbers of centimetres.
- **Family and figure:** the family `measure`, which `comparing-lengths` starts, with a new scene `ruler`. A ruler
  or a tape measure under objects that slide along it, with markers that snap to the centimetre marks. The tape can
  zoom out to show whole metres.
- **Interaction that suits the subject:** covering an object with centimetre cubes, sliding an object along the
  ruler, counting the spaces between two ends, dragging a tape's end, sorting objects by the better unit,
  marking an estimate before the ruler shows. Lengths are whole centimetres, and millimetres and half centimetres
  stay out.
- **Exercises that suit the subject:** the engine draws a length and the reader draws a line of that length, pulls
  a tape out to a length in metres and centimetres, or marks a length on a blank strip. The readout stays hidden.

## What the story takes from earlier stories

The story teaches no earlier idea again. It follows `comparing-lengths` in the chain of counting, length and area,
and `perimeter` follows it.

- Measuring as a number of units of the same length, laid end to end with no gap and no overlap, from `comparing-lengths`. Section
  `centimetres` goes over it on one page, where centimetre cubes cover an object.
- A number line's marks and equal gaps, from `number-line`. Section `ruler` says that a ruler's marks stand in order like a
  number line's, and the length is the number of centimetre spaces between the two ends.
- The world pages of `comparing-lengths` are a sofa and a doorway and a rug in a hall, so this story takes other
  situations: a long jump and cloth cut to length at a market stall.

## Sections

Page folders take the numbers of the section's range, in tens. World pages and challenges sit after the sections,
in the ranges given.

### 010 `centimetres` A unit everyone shares

- **Pages:** 110 to 190. Opens the story at 110.
- **Needs:** measuring as a count of units.
- **Teaches:** a length told to someone else needs a unit that is the same for both people, and two people's hand
  spans differ. A centimetre is that unit, the same length everywhere, about the width of a fingernail, written cm
  with a page for the way it is written. `comparing-lengths` teaches that units need to be the same length, and this
  section is where the reader meets the unit everyone shares.
- **Hands on:** the centimetre and cm.
- **Arc:** the opening page is a shelf board ordered by phone, where a hand span means two lengths. No challenge.

### 020 `ruler` The ruler

- **Pages:** 210 to 290. Challenge at 710.
- **Needs:** the centimetre, the number line.
- **Teaches:** a ruler is centimetre cubes laid end to end with a mark where each one ends, as the marks on a
  number line do. With one end at 0, the number at the other end is the length. From another mark, the length is
  the number of spaces between the ends, and counting the marks gives one too many. An end between two marks is "a bit more
  than 6" or "nearly 7", and the length is given to the nearest centimetre.
- **Hands on:** the ruler, measuring from 0 and from another mark, to the nearest centimetre.
- **Arc:** the challenge draws a length and the reader draws a line of that length from a start that is not 0.

### 030 `metres` The metre

- **Pages:** 310 to 390. World pages at 610 and 620. Challenge at 720.
- **Needs:** the ruler.
- **Teaches:** a metre is 100 centimetres, about the length from the floor up to a door handle, written m. A tape
  runs on past 100 as 101, 102, and the reader counts in tens across the hundred to read it. A length past a metre
  is read in metres and centimetres, and 1 m 40 cm is the same length as 140 cm, one hundred centimetres and forty
  more. One sentence of 330 says that the length with more centimetres is the longer, as `comparing-lengths` taught with clips.
- **Hands on:** the metre, m, metres and centimetres together, comparing by the number of centimetres.
- **Arc:** the world page 610 is a long jump measured from the board, and 620 is cloth cut to length at a market
  stall. The challenge pulls a tape out to a drawn length from 1 m 5 cm to 1 m 95 cm.

### 040 `estimating` Estimating

- **Pages:** 410 to 490. Challenge at 730. Ends the story at 810.
- **Needs:** the ruler, the metre.
- **Teaches:** a few lengths you know well help you judge others: 1 cm is about the width of a fingernail, 10 cm
  about the width of a hand from the tip of the thumb to its other side, and 1 m about the length from the floor up to a door handle.
  An estimate is a length close to the real one, said with "about", and checking it with a ruler makes the next
  estimate better. An estimate first tells you the better unit for a length, centimetres for a stamp or a pencil and
  metres for a room or a bus. Counting strides of about a metre estimates a long length.
- **Hands on:** nothing inside this story. The end page names `perimeter`, which follows, and `mass`, `capacity`,
  `area-by-counting-squares`, `tenths-and-hundredths`, `triangles` and `quadrilaterals-and-polygons`.
- **Arc:** the challenge draws a length and the reader marks it on a strip that shows 0 and 10 cm only, then checks.
  It combines the ruler with estimating.


## Engine

The story takes the family `measure` that `comparing-lengths` starts, with two new scenes: `measure/ruler` for every
figure that measures, and `measure/sort` for the cards sorted by the better unit. `ruler` takes from `line-up`, as
they are, the words thing, object, space, start end, other end, place and row, the keys of `objects` and `spaces`,
the units and their lengths in whole centimetres, the fields `unit`, `lay`, `laid`, `clear`, `stretch`, `reading`
and `readout`, the looks `bench`, `floor` and `hall`, the start line, the links `count`, `count-<id>`, `gaps` and
`overlaps`, and the drawings of `figures.js`. "Start end" stays a word of this design: the figure and its strings say
"left end" and "right end", as the terms rule.

The words added in this part: the **tool** is the ruler, the tape measure or the strip under the things. A **mark**
is a line across the tool at a whole centimetre, and a **space** of the tool is the centimetre between two marks next
to each other. The **page's thing** is the one object, space or drawn line of a page, or the tape on a page without
any of them. A thing is **on the tool** while the tool lies under both its ends with its marks on show.

What the sections draw and change, and what meets it:

| Section | The figure draws, the reader changes | Taken by |
|---|---|---|
| 010 `centimetres` | a shelf board measured in two people's hand spans, one row each, giving two numbers (110), centimetre cubes laid end to end along an object and counted, rows with gaps or overlaps to put right, a fingertip whose nail covers one cube, a length written as "6 cm" beside the count of cubes | `ruler` with `tool: none`: `unit` with the hand spans and `cube`, `lay`, `laid`, `clear`, the object `fingernail`, the links `count`, `hand-spans-a`, `hand-spans-b`, `gaps`, `overlaps` and `length` |
| 020 `ruler` | cubes laid along an object that leave a numbered mark where each ends, so the marks make a ruler, an object slid along a ruler with its left end on 0 or another mark, the numbers at its two ends, its spaces counted by tap and its marks counted to show one too many, a number sentence such as 9 − 3 = 6, a ruler broken off before 0, an end between two marks read as "nearly 7" and the length to the nearest centimetre, a line drawn with a pencil along the ruler, and the challenge 710 | `tool: blank` with `build`, `tool: ruler`, `at`, `from`, `tap`, `written`, lengths in tenths, `draw`, the links `left`, `right`, `spaces`, `marks`, `written` and `length`, the goal `draw-line` |
| 030 `metres` | a tape measure whose end the reader pulls out of its case, numbers that run on past 100, the 100 mark that reads "1 m" when the reader switches the marks, a bracket over 1 m and the centimetres more, a door whose handle is 1 m up from the floor, two objects on one tape compared by their numbers, the long jump from the take-off board (610), cloth pulled from a roll along a stall's counter (620), and the challenge 720 | `tool: tape`, `pull`, `marks`, `metre`, the looks `floor`, `pit` and `stall`, the object `door`, places 1 and 2, `reading`, `stretch` on `cloth`, the links `metres`, `length-<id>` and `metres-<id>`, the goal `pull-tape` |
| 040 `estimating` | the width of a hand and a fingernail beside a strip with only the 0 and 10 cm marks, an estimate set before the ruler shows, then measured and checked as too long or too short, strides of 1 m counted across a hall and then measured, cards sorted into centimetres and metres, and the challenge 730 | `tool: strip`, `estimate`, `measure`, the object `hand`, `look: hall` with `unit: stride`, the links `estimate` and `check`, the goal `estimate-line`, and the scene `measure/sort` |

### measure/ruler (`new`)
Draws: things that have a length, to scale, on a tool under them. On the bench, place 1 lies along the tool's top
edge and place 2 along its lower edge, and the tray lies under both, as in `line-up`. A centimetre on the tool is the
same width as a centimetre cube, so a cube covers one space. The reader slides objects along the tool, lays units,
counts spaces and marks, draws a line with a pencil, pulls the end of the tape out of its case, estimates a length
and measures it. Used by: `centimetres`, `ruler`, `metres` and `estimating`, every page with a figure except the
sorting page of `estimating`.

The units of `line-up` keep their lengths, and these are added: `cube` 1 cm, `hand-span-a` 15 cm, `hand-span-b`
20 cm, `stride` 100 cm.

| Field | Values | Draws and does |
|---|---|---|
| `look` | `bench` (default), `floor`, `pit`, `stall`, `hall` | `bench`: the table of `line-up` seen from above, the tool lying across it. `floor`: things standing on one floor as in `line-up`, the tape standing up from the floor between place 1 at its left and place 2 at its right, for heights and the door handle. `pit`: a long jump seen from the side for 610, the take-off board at the left, its edge on the 0 of the tape, a sand pit to the right with the mark of the jumper's heel, which is a space `jump`. `stall`: a market stall's counter seen from above for 620, a roll of cloth at the left, and the tape stuck along the counter's front edge from 0 at the roll's edge. `hall`: the hall of `line-up`, a floor of square tiles seen from above with the left wall on the start line, here longer, for strides. |
| `tool` | `none`, `blank`, `strip`, `ruler` (default on bench), `tape` (the only tool of floor, pit, stall and hall) | `none`: the bench of `line-up` with its start line and no tool, for cubes and hand spans. `blank`: a strip with no marks, which `build` marks. `strip`: a strip with the 0 mark and the 10 cm mark alone, each with its number. `ruler`: a wooden ruler with a little room before its 0 mark, a mark at every centimetre, longer marks at every fifth, and the numbers as the ruler drawing of `figures.js` writes them: at every mark while marks stand 20px apart or more, else at every fifth. A page with an object in place 2 gets marks and numbers along both edges. `tape`: a tape measure. Its case sits at the far right (on the floor look at the top), and its end, a metal tab that is a 44px handle, is pulled out of it: the reader drags the end of the tape away from the case, the tape unrolls behind it, and its numbers run from 0 at the end towards the case, so they rise from left to right (from the floor up). The end snaps to the whole centimetre, and onto a thing's left end within 12px. Arrow keys move it a centimetre. On the stall the tape is stuck down and has no case. |
| `from` | whole cm from 0 (default 0) to 5 | The number at the ruler's first mark. Above 0, the ruler is drawn broken off at its left edge, so 0 and the marks before `from` are gone. |
| `to` | whole cm | The number at the tool's last mark. A ruler from 10 to 100 (default 15), a strip 20 (default) or 30, a tape the most it pulls out, where its case sits, up to 200 with `marks: cm` and up to 1000 with `marks: m` (default the least multiple of 10 past every thing). |
| `objects` | a list of objects with the keys of `line-up` and of the table below | The objects of the page. |
| `spaces` | as in `line-up`, with the kind `jump` added for the pit | The jump is the space from the board's edge to the heel mark. The space `hall` of `line-up` reaches from wall to wall. |
| `unit` | as in `line-up`, with `cube`, `stride`, and the segment `{ segment: [hand-span-a, hand-span-b], start }` | The pile and the rows of `line-up`. Cubes lie in a box, and the rows of the segment are named "Hand span A" and "Hand span B", drawn as a hand spread wide, the A hand smaller. `stride`: the pile is a button "Take a stride", and each stride lays a footprint 100 cm on from the last, from the left wall, with a dotted arc between them and its number. The button rests when the next stride would end past the far wall, so the hall's last piece shows as the bit left over. |
| `lay`, `laid`, `clear` | as in `line-up` | The button of `clear` names the unit, "Take the cubes back". |
| `build` | `true`, `false` (default) | Each cube laid in the row of the object in place 1 leaves a mark on the blank strip under its right end, with the cube's number, and the first cube leaves the 0 mark under the object's left end. The marks pop in. "Take the cubes back" leaves the marks, which make a ruler. |
| `tap` | `spaces`, `marks` | A tap on the ruler between the thing's ends numbers the next space (or the next mark) along from its left end, 1, 2, 3, so a reader counts by touch or by key. The numbers pop in, and a move of the thing takes them off. |
| `written` | `true`, `false` (default) | The number sentence of the thing's two ends under the ruler, the number at the right end minus the number at the left end, such as 9 − 3 = 6, drawn with the kit's written line. |
| `draw` | `true`, or `{ at }` with a mark | A pencil lies on the tool, a 44px handle. With `at`, its tip stands at that mark as the page opens, else the reader's first press on the tool's top edge puts it on the nearest mark. A drag of the pencil draws a line along the edge from that mark to its tip, and the tip snaps to the whole centimetre. The line is the page's thing. |
| `pull` | whole cm (default 20) | How much tape is out of the case as the page opens. |
| `marks` | `cm` (default), `m`, or `{ segment: [cm, m], start }` | `cm`: the tape writes centimetres, a mark at every centimetre while marks stand 4px apart or more, longer marks at every tenth, numbers at every tenth while they stand 28px apart, else at every fiftieth, so they run 90, 100, 110. `m`: a long mark with "1 m", "2 m" at every whole metre and a short mark at every tenth centimetre with no number. The segment, named "Marks" with "Centimetres" and "Metres", switches them, and the numbers fade from one to the other in place, since the 100 mark and the 1 m mark are one mark. |
| `metre` | `true`, `false` (default) | A bracket over the tape from 0 to 100 with the words "1 m", and a second from 100 to the thing's right end, or to the case, with the centimetres more, such as "40 cm". |
| `reading` | as in `line-up` | A sentence that compares the objects in places 1 and 2, "The scarf is longer than the ribbon.", and a dash while either is off the tool. |
| `estimate` | `{ stepper: [lo, hi], start }` or `{ slider: [lo, hi], start }` in cm | The reader's estimate of the length of the page's thing, a control named "Estimate" that writes "about 14 cm". |
| `measure` | `true`, `false` (default) | The tool hides its marks until the reader presses "Measure": the strip shows only its two marks and the tape stays in its case. Measure slides a ruler in under the strip with its 0 at the strip's 0, or pulls the tape out with its end at the thing's left end and its case past the right end. A change to the estimate, the drawn line or the strides hides the marks again. |
| `readout` | a list of link ids | Chips in the panel. |
| `challenge` | the goals `draw-line`, `pull-tape` and `estimate-line` | The goals below. |

The lens: while a centimetre is narrower than 12px on the stage, a window above the tool shows about 16 cm of it
around one place at 21px a centimetre, with a mark at every centimetre and a number at every mark below 100 and at
every fifth from 100. Its tip points at the place the reader moved last: the right end of an object or of the drawn
line, or the mouth of the case. It is the lens of `line`, whose frame moves into the kit (see the build order). On
`marks: m` the lens stays shut.

Each entry of `objects` takes the keys `kind`, `length`, `place`, `at`, `fixed`, `stretch`, `laid` and `id` of
`line-up`, with these changes:

| Key | Values | Draws and does |
|---|---|---|
| `kind` | bench: the kinds of `line-up` and `board`, `feather`, `leaf`, `carrot`, `spoon`, `scarf`, `fingernail`, `hand`. floor: the kinds of `line-up` and `door`. stall: `cloth` | `board` a shelf board, `scarf` a long knitted scarf, `fingernail` a fingertip lying across the tool whose nail covers 1 cm, `hand` a hand laid flat with the thumb against it, 10 cm across, `door` a door standing on the floor with its handle 100 cm up, its length the handle's height, cut at the top of the stage. `fingernail`, `hand` and `door` have their lengths fixed and take no `length`. |
| `length` | whole cm, from 3, or with one tenth of .2, .3, .7 or .8 | A tenth puts the right end between two marks, near enough to one of them that "nearly 7" or "a bit more than 6" is plain, as the terms rule. A text writes no tenth. |
| `place` | 1, 2, or left out for the tray | On the bench, place 1 along the tool's top edge and place 2 along its lower edge. On the floor, place 1 at the left of the tape and place 2 at its right. |
| `at` | whole cm | How far the start end lies from the start line, which is the number on the tool under the left end, as the ruler's 0 lies on the start line. A drag of an object along the tool snaps its left end to the whole centimetre, so an end in tenths stays between two marks. |
| `stretch` | `true`, `false` (default) | As in `line-up`, for the ribbon on the bench and the cloth on the stall. The cloth comes off its roll to the whole centimetre. |

A thing's length is to the nearest centimetre: the number at the mark nearest its right end minus the number at its
left end.

| Link id | Reads |
|---|---|
| `length` | The length of the page's thing in centimetres, "8 cm", while it is on the tool. On a page with `tool: none`, the length once a row of cubes measures the object. A dash while the thing is off the tool, before Measure, and on a page whose lengths reach past 199 cm. |
| `length-<id>` | The same for each object or space on a page with two or more, as `length-scarf`. |
| `metres` | The length of the page's thing in metres and centimetres, "1 m 40 cm", "1 m", or "60 cm" below a metre, while it is on the tape. |
| `metres-<id>` | The same for each thing on a page with two or more. |
| `left` | The number on the tool at the left end of the page's thing, "3". |
| `right` | The number at its right end, "9", or "nearly 7" and "a bit more than 6" for an end between two marks. |
| `spaces` | The spaces between the two ends of the page's thing, "6". |
| `marks` | The marks from its left end to its right end, both ends counted, "7". |
| `written` | The number sentence, "9 − 3 = 6". |
| `count`, `count-<id>`, `gaps`, `overlaps` | As in `line-up`, for cubes, hand spans and strides. |
| `hand-spans-a`, `hand-spans-b` | On a page with the hand span segment, the number of units in each row. |
| `estimate` | The reader's estimate, "about 14 cm". |
| `check` | After Measure, the estimate against the length: "2 cm too short", "3 cm too long", or "the same as the length you measure". A dash before. |
| `reading` | As in `line-up`. |

The readouts are named "Length" for `length`, after the object for `length-<id>`, "Metres and centimetres" for
`metres`, "Left end", "Right end", "Spaces" and "Marks", "Cubes", "Hand spans" or "Strides" for `count`, "Hand span A"
and "Hand span B", and "Your estimate" for `check`. `written` and `reading` take no readout, since the figure writes
them, and `estimate` is the control's own value.

| Goal | Draws | Reached |
|---|---|---|
| `draw-line` | A length from `length: [lo, hi]` and a mark from `at: [lo, hi]`, from 1, on a ruler to `to` (default 15). The pencil's tip stands at the drawn mark. The goal line: "Draw a line 7 cm long from the mark at 3." | On Check, when the drawn line is the drawn length. The notes: "The line is too short." and "The line is too long." The hint: "First find the mark at 3. Then count 7 spaces to the right, one for each centimetre, and stop at the mark you reach." Its reach fails a draw whose line ends past `to`. |
| `pull-tape` | A length from `length: [lo, hi]`, from 105 to 195 in the brief, on a tape to 200 with `marks: cm`, and a `pull` at least 20 cm from it. The goal line: "Pull the tape out to 1 m 45 cm." | On Check, when the number at the mouth of the case is the drawn length in centimetres. The notes: "Pull the end of the tape further out." and "The tape is out too far." The hint: "1 m is 100 cm, so 1 m 45 cm is 100 cm and 45 cm more. Count in tens past 100 to 140, then 5 more." |
| `estimate-line` | A length from `length: [lo, hi]` other than 10, on a strip to 20 (or 30) with its 0 and 10 marks, a pencil at 0, and how close counts from `within` (default 2 cm). The goal line: "Draw a line about 14 cm long from 0." | On Check, the ruler slides in under the strip and the line stays as drawn until Another one, since an estimate is checked once. Reached when the line is within `within` cm of the length. The note: "Your line is 11 cm long, 3 cm too short. Try another one." The hint, for 14: "14 is 4 more than 10. Go past the mark at 10 by about 4 fingernails." For 6: "6 is 4 less than 10. Stop about 4 fingernails before the mark at 10." |

Fields that go together:
- `tool: none` takes the bench, `unit` and up to 2 objects in places 1 and 2 or the tray. It leaves out `from`, `to`,
  `build`, `tap`, `written`, `draw`, `pull`, `marks`, `metre`, `estimate` and `measure`.
- A page with cubes keeps every thing and the tool within 16 cm, so a cube is 20px wide on a 390px phone. A row of
  hand spans lies on an object a whole number of both spans long, such as the 60 cm board. `stride` takes the hall
  and its one space `hall`, from 200 to 900 cm in whole tens, and leaves the rule of whole units of `line-up` out.
- `build` takes `tool: blank`, `unit: cube` and one object in place 1 at 0.
- `tap`, `written`, `left`, `right`, `spaces` and `marks` take a ruler and one thing on it, an object or a drawn line.
  `tap` takes a ruler of at most 16 spaces between its first mark and `to`, so a space is a 20px target on a phone.
- A length in tenths takes a ruler on the bench and leaves out `unit`, `tap` and `written`.
- `from` takes a ruler. `to` minus `from` is at least 5.
- `draw` takes a ruler or a strip and no objects. `draw` on a strip starts at 0.
- `pull`, `marks` and `metre` take the tape. A tape past 200 cm takes `marks: m`, and its things are whole tens of
  centimetres and link `metres` alone. `metre` takes `marks: cm` and a thing from 100 to 199 cm, or the tape alone.
- `estimate` takes `measure` and one object. `measure` takes a strip, or a tape on the bench or in the hall.
- `pit` takes one space `jump` from 100 to 199 cm. `stall` takes one `cloth` with `stretch` and a tape to 200.
  `floor` takes 1 or 2 things of its kinds, in places 1 and 2, up to 199 cm.
- `reading` takes two objects, in places 1 and 2.
- A challenge page names its goal alone with its ranges, since the goal draws the tool and the things, and offers no
  link and no readout.

### measure/sort (`new`)
Draws: cards of things of very different lengths, each a drawing with its name, in a row at the top, and two bins
under them named "Centimetres" and "Metres". The reader drags a card into a bin, or taps a card and then a bin, or
picks both by key. A card in the bin of its better unit turns over to show its length said with "about", such as
"about 12 m", and stays. A card in the other bin glides back to its row with a short shake, which the reduced motion
preference skips. The cards are drawn at one size, since a stamp and a bus cannot share a scale. Used by:
`estimating`.

| Field | Values | Draws and does |
|---|---|---|
| `things` | a list of 3 to 8 kinds: `stamp` 3 cm, `key` 6 cm, `crayon` 9 cm, `spoon` 15 cm, `pencil` 17 cm, `shoe` 20 cm, `book` 25 cm, `door` 2 m, `car` 4 m, `room` 5 m, `bus` 12 m, `pool` 25 m | The cards, in the order listed. A thing shorter than a metre has centimetres as its better unit, and a thing of 2 m or more has metres. The kinds that `ruler` draws too take the drawings of `figures.js`. |
| `reading` | `true`, `false` (default) | A line of words under the figure about the card sorted last, the same for either bin: "A bus is about 12 m long, so metres are the better unit." A dash before the first. |
| `readout` | a list of link ids | Chips in the panel. |

| Link id | Reads |
|---|---|
| `sorted` | The number of cards in their bins, "3". |
| `reading` | The sentence of `reading`. |

The readout of `sorted` is named "Sorted". The page has no challenge.

### Fields the section plans added
Each plan's Contract holds the detail.

| Field | Section | Draws and does |
|---|---|---|
| `laid` with a unit | 010, page 110 | A `laid` entry can name a unit, `{ at, unit: hand-span-a }`, and lands in that unit's row, A's above the object and B's below it. Page 110 opens with A's row laid and `unit: hand-span-b` as the pile, with no segment, since switching units repeated `comparing-lengths` 350. |
| `spell` | 010, page 120 | `true` or `false`. Lengths are written in full, so `length` reads "9 centimetres" a page before 140 brings in cm. |
| `label` | 010, page 140 | `true` or `false`. While a row of cubes measures the object, the figure writes its length on it as "9 cm". A tap or Enter writes "9 centimetres", and another writes "9 cm" again. |
| `pull-tape` hints | 030, challenge 720 | Three forms: a whole number of tens past 100 ("Count in tens past 100 to 140."), fewer than 10 cm past 100 ("Count 7 marks past 100, to 107."), and the Engine part's own hint for the rest. |

The fingertip laid across a row of cubes is out: page 130 was dropped at the order check.

### Build order
1. `comparing-lengths` builds the family `measure` and its scene `line-up` first, in its three passes.
2. The kit takes the frame of the lens from `line/lens.js`, the window, its clip, its tip and its place on the stage,
   as `kit/lens.js`, and `line` keeps drawing what shows inside it. `line` passes its tests unchanged. This step
   touches no file of `measure` and can be built side by side with step 1.
3. `measure/ruler`, by the author of `line-up`, in four passes in the order of the sections, each verified before
   the next. It loads `line-up-model.js` for the objects, the places, the tray, the rows and the snaps, and
   `figures.js` for the drawings, so it starts after step 1.
   1. `centimetres`: the scene, `tool: none`, places 1 and 2, the units `cube`, `hand-span-a` and `hand-span-b`, the
      object `fingernail`, the links `length`, `count`, `hand-spans-a` and `hand-spans-b`.
   2. `ruler`: the tools `blank`, `strip` and `ruler`, `from`, `to`, the drag along the tool, lengths in tenths,
      `build`, `tap`, `written`, `draw`, the links `left`, `right`, `spaces`, `marks` and `written`, and the goal
      `draw-line`.
   3. `metres`: the tape and its end, the lens (after step 2), `pull`, `marks`, `metre`, the looks `floor`, `pit` and
      `stall`, `door`, `cloth`, `reading`, the links `metres`, `length-<id>` and `metres-<id>`, and the goal
      `pull-tape`.
   4. `estimating`: `estimate`, `measure`, the object `hand`, the hall with `stride`, the link `check`, and the goal
      `estimate-line`.
4. `measure/sort` shares no code with `ruler` but the drawings of `figures.js`, and can be built side by side with
   step 3 once the family exists.

The Turkish strings take their words from `i18n/terms/tr.yaml`. Each string that names a term of this story, such as
"Centimetres", "Metres", "Left end", "Spaces", "Estimate", the readings and the goal lines, waits in English until
the file has it.
