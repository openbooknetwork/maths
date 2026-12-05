# Design what the story needs from the engine

Design what the story needs from hesap, the maths engine, whose source is in `../hesap`. You write a design into
the story's brief and change no code. Every section plan picks its figures from your design, and the engine author
builds it. A thing has one name in your design, across every scene and every section.

Read these first, together in one turn:

- `content/<story>/.plan/brief.md`: the family, the figure, the interaction and the sections.
- `content/<story>/.plan/research.md` and `content/<story>/.plan/terms.md`: the examples and the words the figures
  have to show.
- `content/<story>/.plan/rules.md`, the standing rules of this story.
- `../hesap/AGENTS.md`, how hesap is built and its rules for controls.

Then read the family the brief names, in `../hesap/src/families/<family>/`, and `../hesap/src/kit/`.

## Steps

1. **Needs.** For each section of the brief, list what its figure draws and what the reader changes on it, in
   general words, such as "two rows of objects, a line from an object of one row to an object of the other".
2. **Reuse.** Match each need to a scene and a field the family has. A need that an existing field meets takes
   that field.
3. **Scenes.** Group what is left into new scenes. Sections whose figures draw the same objects share a scene, and
   a figure of other objects is a scene of its own. For each scene fix:
   - each field, its values, and what it draws and does
   - each link id a text can link, with what it reads
   - the fields that go together and the ones a page sets alone

   Name each thing after the family's existing names. A field that two scenes take has one name and one meaning
   in both.
4. **Order.** Say which scenes share code and are built one after the other, and which can be built side by side.
5. **Brief.** Write the design into `content/<story>/.plan/brief.md` as its part "## Engine", in the layout below.
   Then check the task: where it says the part lacks something, the context lists it under `lacks`.

## The layout of "## Engine"

```
## Engine

### <family>/<scene> (`new`, or as it is)
Draws: what the scene draws. Used by: the sections.

| Field | Values | Draws and does |
|---|---|---|

| Link id | Reads |
|---|---|

### Build order
Per family, its scenes in the order they are built. Then the families that can be built side by side, and the
ones that follow each other since they change the same part of the kit.
```

The part is the last of the brief. Each scene has a heading of the third level that starts with its family and its
scene, `### measure/line-up`: the tasks read the story's families from these headings, in the order the part first
names them, and the families are built in that order. "### Build order" is a heading of the same level.

Write only the "## Engine" part of the brief.

## Your report

The scenes, the families in the order the part first names them, and each point where a section asks for a figure
outside hesap's rules, with what you designed in its place.
