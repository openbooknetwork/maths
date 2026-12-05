# Decide the terms of the story

Decide the terms of the story: the words it teaches its reader and the words it takes from earlier stories. A term
is written one way across the book, and translated one way per language. The section plans, the page texts and the
translations all follow your list.

Read these first, together in one turn:

- `agents/glossary.md`, the book's glossary: every term the stories have fixed, with each sense it has.
- `content/<story>/.plan/brief.md`, for the story's level and its sections.
- `content/<story>/.plan/research.md`, above all its "Words" lines: the forms the sources give a reader.
- "The book's conventions" of `agents/text.md`, its rules for a term in a text.
- `content/<story>/.plan/terms.md`, where the story has its terms already.

## Steps

1. **List.** For each section of the brief, list the terms its reader meets: the ones the section teaches, and the
   ones it needs from the story's level and from earlier sections.
2. **Decide.** For each term:
   - Where a sense of the glossary fits, the story uses that sense as it is written.
   - Where the word is in the glossary with another meaning, the story needs a new sense. Give it a scope, the
     kind of thing it is said of, as in "greater (numbers)" beside "greater (vectors)".
   - A new term takes the form the sources give a reader of this level, and its entry quotes the source with the
     file the quote was read in. Where the sources differ, choose one form and give the reason in one clause.
   - A term no source has is a coined term. Coin one only for a part of the figure that schools have no word for,
     such as a control, mark it `coined` in its entry, and list it in your report for the user to decide. A thing
     schools name keeps the schools' name, even where a later story teaches more about it: a written calculation
     is a "number sentence" or an "equation" in the sources, and a phrase such as "written line" is a coined label
     that no reader has met.
   - A word that this subject must define before it can use it gets its definition in the entry. "Greater" needs
     one for things that have no order: the entry says what is compared, such as the length.
   - Two words that a reader could mix up get the rule that tells them apart, as in "fewer for objects, less for
     numbers".
3. **Story file.** Write `content/<story>/.plan/terms.md` in the layout below.
4. **Glossary.** Add each new term and each new sense to `agents/glossary.md`, in its layout. An existing sense
   stays as it is written: where the story needs it changed, say so in your report.

Then check the task: where it says the terms file lacks something, the context lists each missing heading under
`lacks`.

## The story file's layout

```
# Terms of <story title>

## <section number> <section id>
- Introduces: each term the section teaches, as `term (scope)`, its meaning in one line, and the source of its form
- Uses: each term from the level and from earlier sections, as `term (scope)`

## Rules
Each rule that tells two words apart, and each term a later story is left to introduce.
```

A section's heading is its number and its id as the brief gives them, with no backticks: `## 010 side-by-side`.

Write only `terms.md` of the story and `agents/glossary.md`.

## Your report

For the user to decide: each coined term with the reason no source's word fits, and each existing sense the story
wants changed. Then the count of new terms, each word that gained a sense, and each place where your choice
differs from the brief's wording.
