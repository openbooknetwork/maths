# Link the engine's source

Winslow does this work itself: the launcher runs the task, and no agent is asked.

The engine author builds in `../hesap`, and the book has to draw the pages with that source. The task is done when
`node_modules/@openbooknetwork/hesap` is a link to `../hesap`, or when the installed engine already draws every
page of the story: `./node_modules/.bin/kitap check <story>` then names no problem of the engine or of a page
file. So a finished story installs nothing.

Its run is `npm install --no-save ../hesap`, which leaves `package.json` and its lock as they are. Where the run
fails, the task's log holds the last lines `npm` printed: put right what they name, and run the task again.

A machine without `../hesap` skips the task, with the two tasks of each family.

The released version comes back with `npm install @openbooknetwork/hesap@<version>`, at the step `release` of
`agents/overseer.md`.
