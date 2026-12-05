// SessionStart after a compaction. A summary keeps what was done and drops the orders, so the overseer of a story is
// told where they are. What a hook prints at SessionStart is added to the session's context.
console.log('This session was compacted. If you are the overseer of a story, run `node scripts/start.mjs <story> overseer all` and read again what it lists before your next dispatch. `decisions.md` says which steps and waves are done and which wave was started.');
