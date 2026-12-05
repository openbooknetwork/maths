# Cloud runs

For a story built in a Claude Code cloud session, where no user sits at the terminal. `agents/overseer.md` holds,
with the changes below. Do not stop to ask the user: the run ends with the pull
request it opens itself.

## The environment

The session holds this repository alone, with the engine as npm released it. Start a plain session, in Accept
edits mode: it reads `.claude/settings.json`, whose rules let every command run and whose hooks check the work. A
hook installs the packages with `npm ci` as the session starts, so the environment needs no setup script.

The network needs the curriculum sites and the addresses of `references.urls`. A run that starts at `build` is
served by a list of those hosts. A run with `outline` needs full access, since the researcher finds its addresses
as it searches.

First, in every session:

1. `uv sync`, which installs Winslow and the workflows' packages into `.venv/`. Then start the Winslow server in
   the background, as "The run" in `agents/overseer.md` says. A container holds no review round. Where the run
   goes on with a story whose reviews passed elsewhere, run `uv run python -m story.tools.adopt <story>` first, as
   "What the plan folder holds" there says.
2. `node scripts/fetch-curricula.mjs`, and `./node_modules/.bin/kitap sources <story>` where the story has a
   `references.urls`. Git leaves both sets of files out, and every checker reads them.
3. `node scripts/shots.mjs counting .cache/probe how-many-apples-are-on-the-stall`. It proves that the container
   has a browser the captures can run. Where it finds none, set `CHROME_PATH`, and where there is none, stop and
   say so: a review with no capture checks nothing about the figure.

## The engine

The engine is built in `../hesap`, which a cloud session does not hold. So `link-engine`, `build-family` and
`verify-family` are skipped, and a cloud run takes the story as far as the released engine draws it.

- **The released engine draws every page.** `build` goes on through the texts, their review and the audit.
- **It lacks a scene or a field.** `write-texts` of each section that needs it is blocked, with the message that
  the engine does not draw the section's pages. The launcher ends, and the run ends with its pull request. It
  holds the plans and the page files, and its text lists what `./node_modules/.bin/kitap check <story>` names. The
  engine is built on the user's machine, by running `build` there with `/build-story <story> local build`, and
  released. A second cloud run of `build` is on a branch that holds `package.json` with its lock at the released
  version.
- **A fault of the figure.** A cloud reviewer or auditor has no `engine-<family>` file in its round, so it writes
  the fault into its report. Read the reports in `.winslow/local/agents/` as the launcher ends: such a fault ends
  the run with a draft pull request that lists it. No cloud run audits a figure it knows is wrong.

## Rulings

Every task where the overseer waits for the user is yours to rule, and so is what a report leaves for a ruling: the
terms at `agree-terms`, with each coined term and each sense of the glossary a story wants changed, the points
against the brief at `settle-brief`, the brief at `agree-brief`, the Headers at `agree-headers`, a page over 250
words, a failure left open at a reviewer's limit of rounds. Write each ruling where its task's file says. Take the
careful side: keep the glossary's sense and word the text round it, cut or split a long page before you list it
under `long`, and take a challenge out where it cannot be made fair. Write each ruling also into `decisions.md` as
`cloud ruling: <what>, since <reason>`, so the review reads them in one place.

An address the researcher cannot fetch is ruled the same way: the section goes on with what was read, and the
unread address goes into `decisions.md` as a cloud ruling.

Where `content/<story>/.plan/brief.md` is missing, stop and say so. A brief is written with the user.

## Commits

You make the commits, on the session's branch and never on `main`. Commit at the end of each step, by paths, with
the step's name in the message, and push the branch each time: a container that is taken away keeps nothing that
was not pushed. The paths are those of "Commits" in `agents/overseer.md`.

## What stays with the user

- **The engine and its release,** as "The engine" above says.
- **The cover.** `node scripts/cover.mjs` adds two images to the asset store, which takes a key the session does
  not hold.
- **The read on a phone.** The user pulls the branch and reads the story with `npm run dev`. The story stays at
  `draft: true` until they agree it.
- **Translations.** `term-forms` and `translation` run only where the prompt that starts the run asks for them.

## The pull request

When the story passes `story`, or the launcher ends with work left that you cannot clear, such as a text that waits
for the engine or a reviewer at its limit of rounds, push the branch and open the pull request yourself, into the
branch the session started from, with the built-in GitHub tools or `gh api repos/{owner}/{repo}/pulls`: `gh pr
create` is refused in a cloud session. Its text lists every cloud ruling of `decisions.md`, each page listed under
`long`, each `new` scene and field the engine still lacks, and each task the launcher left, with its message. It
names no AI as an author. Open it as a draft where the story did not pass.

Two runs on two stories both add rows to `agents/glossary.md`. The second pull request to merge takes the first
one's rows in before it merges.

Then report the story, its page count and the link.
