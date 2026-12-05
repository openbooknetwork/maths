// PreToolUse on Agent. A dispatch of one of the pipeline's roles is the block of "The dispatch" in agents/report.md
// and nothing else, with no name, and one that breaks the form does not start. Other agent types pass untouched.
import { input, role, refuse, ROLES } from './lib.mjs';
import { checkDispatch } from '../scripts/roles.mjs';

const { tool_input: t = {} } = input();
const who = role(t.subagent_type);
if (!(who in ROLES) || typeof t.prompt !== 'string') process.exit(0);
const { problems } = checkDispatch(t.prompt, who, t.description ?? '');
// a named agent starts as a teammate where agent teams are on, and the reports of its own agents then reach nobody
if (t.name != null) problems.push('the call gives the agent a name: leave name out');
if (problems.length) refuse(`This dispatch of ${who} breaks the dispatch form of agents/report.md: ${problems.join('; ')}. Send the block alone as the prompt, with the description "<step> <section, family or language> <role> <task>".`);
