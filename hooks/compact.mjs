// SessionStart after a compaction. A summary keeps what was done and drops the orders, so the overseer of a story is
// told where they are. What a hook prints at SessionStart is added to the session's context.
console.log('This session was compacted. If you are the overseer of a story, read `content/<story>/.plan/decisions.md` '
  + 'and `content/<story>/.plan/rules.md` again, then run the launcher: its checks say what is done.');
