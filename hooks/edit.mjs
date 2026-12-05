// PostToolUse on Write and Edit. After a change of a page's text it runs kitap check on that page and hands back
// the lines that name the page, with its length and shape notes. Every other file passes. A page.yaml passes too:
// its scene may be one the engine does not draw yet. An agent of the launcher runs with hooks off, and runs the
// check itself.
import fs from 'fs';
import path from 'path';
import { input, run, refuse, root } from './lib.mjs';

const file = input().tool_input?.file_path;
if (!file) process.exit(0);
const rel = path.relative(root, path.resolve(file)).split(path.sep);
const [top, story, kind, name, ...rest] = rel;
if (top !== 'content' || !fs.existsSync(path.join(root, 'content', story ?? '', 'story.yaml'))) process.exit(0);
if (kind !== 'pages' || rest.join('/') !== 'text/en.md') process.exit(0);
const check = run('./node_modules/.bin/kitap', ['check', story, name.replace(/^\d{3}-/, '')]);
const page = `pages/${name}/`;
// of the notes, which a person weighs, the length and the shape are handed back: their limits are rules of agents/text.md
const problems = check.out.split('\n').filter(l => l.includes(page) && (!l.startsWith('text: note:') || / (length|shape): /.test(l)));
if (problems.length) refuse(`${rel.join('/')}:\n${problems.join('\n')}`);
