# Cloud runs

For a story built in a Claude Code cloud session, where no user sits at the terminal. The steps of
`agents/overseer.md` hold, with the changes below. Do not stop to ask the user: the run ends with the pull
request it opens itself.

## The environment

The session holds this repository alone, with the engine as npm released it. Start a plain session, in Accept
edits mode: it reads `.claude/settings.json`, whose rules let every command run and whose hooks check the work. A
hook installs the packages with `npm ci` as the session starts, so the environment needs no setup script.

The network needs the curriculum sites and the addresses of `references.urls`. A run that starts at `pages` is
served by a list of those hosts. A run with `research` needs full access, since the researcher finds its addresses
as it searches.

First, in every session:

1. `node scripts/fetch-curricula.mjs`, and `./node_modules/.bin/kitap sources <story>` where the story has a
   `references.urls`. Git leaves both sets of files out, and every checker reads them.
2. `node scripts/shots.mjs counting .cache/probe how-many-apples-are-on-the-stall`. It proves that the container
   has a browser the captures can run. Where it finds none, set `CHROME_PATH`, and where there is none, stop and
   say so: a review with no capture checks nothing about the figure.

## The engine

The engine is built in `../hesap`, which a cloud session does not hold. So a cloud run takes the story as far as
the released engine draws it. The test is `./node_modules/.bin/kitap check <story>` after `order`: it names each
scene and field the released engine lacks.

- **It names none.** The step `engine` has no work, and the run goes on through `pages` and `story`.
- **It names one.** The run ends after `order`. Its pull request holds the plans and the page files, and its text
  lists what the check named. The engine is built on the user's machine, with
  `/build-story <story> local engine engine`, and released. The second cloud run is
  `/build-story <story> cloud pages pages`, on a branch that holds the merged plans and `package.json` with its
  lock at the released version. `story` then runs locally, where a fault of the figure is fixed in the same
  session.
- **A fault of the figure.** An open fault with `owner: engine-author` ends the run where it is found, with a
  draft pull request that lists it. No step of a cloud run audits a figure it knows is wrong.

## Rulings

Every step where the overseer waits for the user is yours to rule, and so is what a lead sends up: the brief at
`final-brief`, the Headers at `order`, a coined term, a sense of the glossary a story wants changed, a page over
250 words, a fault left open after the audit's last recheck. Take the careful side: keep the glossary's sense and
word the text round it, cut or split a long page before you list it under `long`, and take a challenge out where
it cannot be made fair. Write each ruling into `decisions.md` as `cloud ruling: <what>, since <reason>`, so the
review reads them in one place.

An address the researcher cannot fetch is ruled the same way: the section goes on with what was read, and the
unread address goes into `decisions.md` as a cloud ruling.

Where `content/<story>/.plan/brief.md` is missing, stop and say so. A brief is written with the user.

## Commits

You make the commits, on the session's branch and never on `main`. Commit at the end of each step, by paths, with
the step's name in the message, and push the branch each time: a container that is taken away keeps nothing that
was not pushed.

## What stays with the user

- **The engine and its release,** as "The engine" above says.
- **The cover.** `node scripts/cover.mjs` adds two images to the asset store, which takes a key the session does
  not hold.
- **The read on a phone.** The user pulls the branch and reads the story with `npm run dev`. The story stays at
  `draft: true` until they agree it.
- **Translations.** `term-forms` and `translation` run only where the prompt that starts the run asks for them.

## The pull request

When the story passes `story`, the run ends after `order` for the engine, or the bound on the audit's rounds stops
it, push the branch and open the pull request yourself, into the branch the session started from, with the
built-in GitHub tools or `gh api repos/{owner}/{repo}/pulls`: `gh pr create` is refused in a cloud session. Its
text lists every cloud ruling of `decisions.md`, each page listed under `long`, each `new` scene and field the
engine still lacks, and each fault still open with its id. Open it as a draft where the story did not pass.

Two runs on two stories both add rows to `agents/glossary.md`. The second pull request to merge takes the first
one's rows in before it merges.

Then report the story, its page count and the link.
