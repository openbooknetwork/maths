// The roles of the story pipeline, its steps in their order, and the form of a dispatch, as agents/report.md and
// agents/overseer.md give them. The hooks and scripts/start.mjs read them here, so a role or a task is added once.
import fs from 'fs';
import path from 'path';
import { createRequire } from 'module';
import { fileURLToPath } from 'url';

export const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const yaml = createRequire(path.join(root, 'node_modules', '@openbooknetwork', 'kitap', 'package.json'))('js-yaml');

export const ORDER = ['brief', 'research', 'terms', 'final-brief', 'engine-design', 'plans', 'order', 'engine', 'pages', 'story',
  'release', 'term-forms', 'translation'];

// scope says what a dispatch of the role names beside the story: a section, a family of the engine or a language.
export const ROLES = {
  researcher: { scope: 'story', tasks: ['digest', 'add'] },
  terms: { scope: 'story', tasks: ['decide', 'add'] },
  'engine-architect': { scope: 'story', tasks: ['design', 'add'] },
  'section-lead': { scope: 'section', tasks: ['plan', 'build'], manager: true },
  'section-coordinator': { scope: 'section', tasks: ['plan', 'fix'] },
  'plan-checker': { scope: 'section', tasks: ['check', 'recheck'] },
  'section-writer': { scope: 'section', tasks: ['write', 'rewrite', 'fix'] },
  'section-reviewer': { scope: 'section', tasks: ['review', 'recheck'] },
  'engine-lead': { scope: 'family', tasks: ['build'], manager: true },
  'engine-author': { scope: 'family', tasks: ['build', 'goals', 'fix'] },
  'engine-verifier': { scope: 'family', tasks: ['verify', 'recheck'] },
  'story-auditor': { scope: 'story', tasks: ['audit', 'recheck'] },
  'term-finder': { scope: 'lang', tasks: ['find'] },
  translator: { scope: 'lang', tasks: ['translate', 'redo'] },
  'translation-reviewer': { scope: 'lang', tasks: ['review'] },
};

const FIELDS = ['story', 'section', 'family', 'scene', 'pages', 'lang', 'terms', 'step', 'task', 'scratchpad', 'note'];
const NOTE_LENGTH = 200;

export const storyDir = story => {
  const dir = path.join(root, 'content', String(story));
  return fs.existsSync(path.join(dir, 'story.yaml')) ? dir : null;
};
// the name a role's report file and handoff take: the section, the role, then the family or the language
export const runName = (role, block) => `${block.section}-${role}${block.family ? `-${block.family}` : block.lang ? `-${block.lang}` : ''}`;
// the word of a dispatch's description that says what it works on
export const subject = block => String(block.family ?? block.lang ?? block.section);

const unfence = text => String(text).trim().replace(/^```[a-z]*\n/, '').replace(/\n```\s*$/, '');

// A dispatch against the form of agents/report.md: the block it opens with, and each way it breaks the form.
// role and description are null for a message that resumes an agent.
export function checkDispatch(prompt, role, description) {
  const problems = [];
  const text = unfence(prompt);
  const end = text.search(/\n[ \t]*\n/);
  let block = null;
  // every value is read as text, so a section written 030 without quotes stays 030
  try { block = yaml.load(end < 0 ? text : text.slice(0, end), { schema: yaml.FAILSAFE_SCHEMA }); } catch { /* no YAML, so no block */ }
  if (!block || typeof block !== 'object' || Array.isArray(block) || !('story' in block)) return { block: null, problems: ['it opens with no block'] };
  if (end >= 0 && text.slice(end).trim()) problems.push('text follows the block');
  for (const k of Object.keys(block)) if (!FIELDS.includes(k)) problems.push(`unknown field ${k}`);
  for (const k of ['story', 'section', 'step', 'task', 'scratchpad']) if (block[k] == null) problems.push(`no ${k}`);
  if (block.story != null && !storyDir(block.story)) problems.push(`no story folder content/${block.story} with a story.yaml`);
  if (block.section != null && !/^(\d{3}|all)$/.test(String(block.section))) problems.push(`section ${block.section} is neither three digits nor all`);
  if (block.step != null && !ORDER.includes(block.step)) problems.push(`unknown step ${block.step}: the steps are ${ORDER.join(', ')}`);
  const known = role && ROLES[role];
  if (known && block.task != null && !known.tasks.includes(String(block.task))) problems.push(`task ${block.task} is not one of ${role}'s: ${known.tasks.join(', ')}`);
  if (known?.scope === 'section' && block.section === 'all') problems.push(`${role} works on one section: give its three digits`);
  if (known?.scope === 'family' && block.family == null) problems.push(`${role} works on one family: name it under family`);
  if (known?.scope === 'lang' && block.lang == null) problems.push(`${role} works in one language: name it under lang`);
  if (block.note != null) {
    const note = String(block.note).trim();
    if (note.length > NOTE_LENGTH) problems.push(`note of ${note.length} characters, where ${NOTE_LENGTH} is the most`);
    if (/\n/.test(note)) problems.push('note of more than one line');
  }
  if (role && description != null && ['step', 'section', 'task'].every(k => block[k] != null)) {
    const form = `${block.step} ${subject(block)} ${role} ${block.task}`;
    if (String(description).trim() !== form) problems.push(`the description is not "${form}"`);
  }
  return { block, problems };
}

// every entry of the YAML lists in one folder of a story's plan
export function planLists(dir, folder) {
  const at = path.join(dir, '.plan', folder);
  if (!fs.existsSync(at)) return [];
  return fs.readdirSync(at).filter(n => n.endsWith('.yaml')).sort().flatMap(n => {
    try { const doc = yaml.load(fs.readFileSync(path.join(at, n), 'utf8')); return Array.isArray(doc) ? doc.filter(e => e && typeof e === 'object') : []; } catch { return []; }
  });
}
