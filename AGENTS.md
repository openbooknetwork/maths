# Agents

Working notes for coding agents in this repository. `README.md` covers the project for people.

The Open Maths Book is a reference and a study aid, built with kitap (`node_modules/@openbooknetwork/kitap`, source
in `../kitap`). A reader picks any story in any order. Every page starts fresh when it opens, and the site stores
no account, progress or score.

Run every command from the repo root, and the book's commands as `./node_modules/.bin/kitap <args>`.

The notes are split by job. Read the file of each job you were given.

| Job | Read |
|---|---|
| Plan and build a story, from its brief to the finished pages | `agents/overseer.md`, then `agents/managing.md` |
| Build a story in a cloud session, unattended | the two above, then `agents/cloud.md` |
| Lead a section or a family of the engine | `agents/managing.md` |
| Report to a manager, write a fault or fix one | `agents/report.md` |
| Check a story, make its cover, find a family | `agents/story.md` |
| Write or edit a page's English text | `agents/text.md` |
| Use a term the book has fixed | `agents/glossary.md` |
| Change the engine, hesap | `../hesap/AGENTS.md` |
| Translate a story or update its translations | `agents/translating.md`, then `node_modules/@openbooknetwork/kitap/agents/translating.md` |

`/build-story <story>` starts a run as the overseer, and `/build-story <story> cloud` an unattended one. The
pipeline's own parts are `.claude/agents/`, `.claude/settings.json`, `hooks/`, and `scripts/roles.mjs`,
`scripts/start.mjs`, `scripts/faults.mjs` and `scripts/shots.mjs`.

The agents of `.claude/agents/` name their own files:

| Agent | Work |
|---|---|
| `researcher` | reads how schools teach a story's subject and writes the digest |
| `terms` | decides a story's terms and keeps `agents/glossary.md` |
| `engine-architect` | designs the scenes and fields a story needs |
| `section-lead` | leads one section from its plan to its reviewed pages, and dispatches the section's agents |
| `section-coordinator` | plans one section and writes its page files |
| `plan-checker` | works a section's plan through before anything is built from it |
| `section-writer`, `section-reviewer` | a section's texts |
| `engine-lead` | leads one family's engine work, and dispatches its author and verifier |
| `engine-author`, `engine-verifier` | what a story needs from one family of hesap |
| `term-finder` | looks up each glossary term in sources of one language and keeps `i18n/terms/<lang>.yaml` |
| `story-auditor` | audits a finished story against its research and the maths |
| `translator`, `translation-reviewer` | a story's translations |
