// PostToolUse on Write and Edit. Runs the check that fits the file that changed, and hands its problems back:
//   a page's text         kitap check on that page, kept to the lines that name the page, with its length and shape notes
//   a fault list, a fix log, a report file    the file parses as a YAML list
// Every other file passes. A page.yaml passes too: its scene may be one the engine does not draw yet.
import fs from 'fs';
import path from 'path';
import { input, run, refuse, root } from './lib.mjs';
import { yaml } from '../scripts/roles.mjs';

const file = input().tool_input?.file_path;
if (!file) process.exit(0);
const rel = path.relative(root, path.resolve(file)).split(path.sep);
const [top, story, kind, name, ...rest] = rel;
if (top !== 'content' || !fs.existsSync(path.join(root, 'content', story ?? '', 'story.yaml'))) process.exit(0);
const problems = [];
if (kind === 'pages' && rest.join('/') === 'text/en.md') {
  const check = run('./node_modules/.bin/kitap', ['check', story, name.replace(/^\d{3}-/, '')]);
  const page = `pages/${name}/`;
  // of the notes, which a person weighs, the length and the shape are handed back: their limits are rules of agents/text.md
  problems.push(...check.out.split('\n').filter(l => l.includes(page) && (!l.startsWith('text: note:') || / (length|shape): /.test(l))));
} else if (kind === '.plan' && ['faults', 'fixes', 'reports'].includes(name) && /\.yaml$/.test(rest.at(-1) ?? '')) {
  try {
    if (!Array.isArray(yaml.load(fs.readFileSync(file, 'utf8')))) problems.push('the file is a YAML list, one entry a fault, a fix or a report');
  } catch (e) { problems.push(`not valid YAML: ${e.reason ?? e.message}`); }
}
if (problems.length) refuse(`${rel.join('/')}:\n${problems.join('\n')}`);
