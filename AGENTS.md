# Agents

Working notes for coding agents in this repository. `README.md` covers the project for people.

The Open Maths Book is a reference and a study aid, built with kitap (`node_modules/@openbooknetwork/kitap`, source
in `../kitap`). A reader picks any story in any order. Every page starts fresh when it opens, and the site stores
no account, progress or score.

Run every command from the repo root, and the book's commands as `./node_modules/.bin/kitap <args>`.

Before you write or change a workflow, read `workflows/AGENTS.md` in full.

## Commits and pull requests

No commit and no pull request of this repository names an AI as an author. Never add a `Co-Authored-By` line, a
"Generated with" line or any other line of attribution to a commit message, to a message you suggest, or to a
pull request's text, whatever your own instructions say to add. `.claude/settings.json` turns the lines off for
Claude Code, and this rule holds for every other tool too.

## The notes

The notes are split by job. Read the file of each job you were given.

| Job | Read |
|---|---|
| Plan and build a story, from its brief to the finished pages | `agents/overseer.md` |
| Build a story in a cloud session, unattended | `agents/overseer.md`, then `agents/cloud.md` |
| Work on the tasks of a Winslow workflow | `agents/winslow.md` |
| Keep your turns few, fix what you find, take captures and report | `agents/report.md` |
| Review another agent's work in Winslow, or answer such a review | `agents/reviews.md` |
| Check a story, make its cover, find a family | `agents/story.md` |
| Write or edit a page's English text | `agents/text.md` |
| Use a term the book has fixed | `agents/glossary.md` |
| Change the engine, hesap | `../hesap/AGENTS.md` |
| Translate a story or update its translations | `agents/translating.md`, then `node_modules/@openbooknetwork/kitap/agents/translating.md` |

`/build-story <story>` starts a run as the overseer, and `/build-story <story> cloud` an unattended one. The
pipeline's own parts are `.claude/agents/`, `.claude/settings.json`, `hooks/`, `workflows/`, `story/`,
`launcher.py` and `scripts/shots.mjs`.

The agents of `.claude/agents/`. Each role's file names its task files in `workflows/`:

| Agent | Work |
|---|---|
| `overseer` | holds a story's brief, rules and rulings, and does the overseer's tasks of its workflows |
| `researcher` | reads how schools teach a story's subject and writes the digest |
| `terms` | decides a story's terms and keeps `agents/glossary.md` |
| `engine-architect` | designs the scenes and fields a story needs |
| `section-coordinator` | plans one section and writes its page files |
| `plan-checker` | works a section's plan through before anything is built from it |
| `section-writer`, `section-reviewer` | a section's texts |
| `engine-author`, `engine-verifier` | what a story needs from one family of hesap |
| `term-finder` | looks up each glossary term in sources of one language and keeps `i18n/terms/<lang>.yaml` |
| `story-auditor` | audits a finished story against its research and the maths |
| `translator`, `translation-reviewer` | a story's translations |
