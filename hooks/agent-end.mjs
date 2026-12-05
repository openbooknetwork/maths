// An agent's report, checked as it is handed back. A worker or a checker of the pipeline ends with the block of
// "The report" in agents/report.md: the block is saved to its report file, each fault it names is in a fault list,
// and each entry of a fix log names a fault that exists. The hook runs on two events, since the harness hands a
// report back in two ways:
//   PreToolUse on SubagentHandback   the report is the call's message, and a report that fails is refused
//   SubagentStop                     the report is the agent's last message, where no handback call was made
// A manager passes: its turn ends each time it waits for its team, and that is no end of its work.
import fs from 'fs';
import path from 'path';
import { input, role, refuse, ROLES } from './lib.mjs';
import { yaml, checkDispatch, storyDir, runName, planLists } from '../scripts/roles.mjs';

const hook = input();
const who = role(hook.agent_type);
if (!(who in ROLES) || ROLES[who].manager || hook.stop_hook_active) process.exit(0);
const handback = hook.hook_event_name === 'PreToolUse';
// at the handback call the payload has the main session's transcript alone, and the agent's own lies beside it
const own = hook.agent_transcript_path ?? path.join(String(hook.transcript_path ?? '').replace(/\.jsonl$/, ''), 'subagents', `agent-${hook.agent_id}.jsonl`);
const transcript = (() => { try { return fs.readFileSync(own.replace(/^~/, process.env.HOME ?? '~'), 'utf8'); } catch { return ''; } })();
// at the stop of an agent that handed its report back, the report was checked at that call
if (!handback && transcript.includes('"name":"SubagentHandback"')) process.exit(0);
const text = String(handback ? hook.tool_input?.message ?? '' : hook.last_assistant_message ?? '');
let block = null;
for (const [, body] of text.matchAll(/```ya?ml[^\n]*\n([\s\S]*?)```/g)) {
  try { const doc = yaml.load(body); if (doc && ['pass', 'faults', 'blocked'].includes(doc.status)) block = doc; } catch { /* not the block */ }
}
if (!block) refuse('End with the report of "The report" in agents/report.md: its block in a fenced yaml block, with a status of pass, faults or blocked, and at most ten lines after it.');

// the dispatch is the block the agent's transcript opens with
let dispatch = {};
try {
  const content = JSON.parse(transcript.split('\n').find(l => l.includes('"type":"user"'))).message.content;
  dispatch = checkDispatch(typeof content === 'string' ? content : content.find(b => b.type === 'text')?.text ?? '', null, null).block ?? {};
} catch { /* no transcript to read */ }
const dir = dispatch.story && storyDir(dispatch.story);
if (!dir) process.exit(0);

const problems = [];
const faults = new Set(planLists(dir, 'faults').map(f => String(f.id)));
for (const id of Array.isArray(block.faults) ? block.faults : []) if (!faults.has(String(id))) problems.push(`the block names the fault ${id}, which is in no fault list: write it there first`);
for (const x of planLists(dir, 'fixes')) if (x.by === who && !faults.has(String(x.fault))) problems.push(`a fix log entry of yours names the fault ${x.fault ?? '(none)'}, which is in no fault list: no fix without its fault`);
const saved = path.join(dir, '.plan', 'reports', `${runName(who, dispatch)}.yaml`);
if (!fs.existsSync(saved)) problems.push(`save the block to ${path.relative(process.cwd(), saved)}, as one entry of its list`);
if (problems.length) refuse(problems.join('\n'));
