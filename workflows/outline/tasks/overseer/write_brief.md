# Write the brief

Write the brief of the story, `content/<story>/.plan/brief.md`, and the story's `story.yaml`. With the user
present, the brief is written with the user. `specs/initial-release.md` and `specs/stories/<story>.md`, where it
exists, are a rough map of the story.

## The brief

Under `## Strategy`: the subject, the level, what the reader can do at the end, the family and figure, and the
kinds of interaction and of exercise that suit the subject. The level stands in a line of its own that starts
`- **Level:**`, since the story auditor reads that line alone.

Then, under `## Sections`, the sections in order. A section is one or more pages on a single concept, or on another
approach to a concept an earlier section taught. Each has a heading of this form and these parts:

```
### 010 `side-by-side` Side by side

- **Pages:** 110 to 190. Opens the story at 110. Challenge at 710.
- **Needs:** what the reader knows from earlier sections
- **Teaches:** the one concept, or the new approach to an earlier one
- **Hands on:** what later sections and the challenges rely on
- **Arc:** its part in the story's arc: the opening page, the world pages, a challenge, the end page
```

A section's number is in tens and has three digits, and the numbers rise. Its id stands in backticks, in lower
case with hyphens. "Pages" gives the range of page numbers its pages take. The tasks read the sections from these
headings.

The engine architect adds the part `## Engine` after the brief is agreed. Leave it out.

## story.yaml

Write `content/<story>/story.yaml` with the fields of `content/counting/story.yaml`, and `draft: true`.

## Your report

The sections with their page ranges, and each point the user left open.
