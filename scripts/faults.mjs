// Lists the faults of a story's fault lists, so a fixer finds its own and a manager sees what is left.
//   node scripts/faults.mjs <story> [--owner <role>] [--state open|fixed|declined] [--section <number>] [--family <id>]
// A fault of a section's pages stands in that section's list whoever owns it, so an engine author's faults are
// spread over several lists: --owner engine-author --family <id> gathers them. With no --state it lists the open
// ones. Each line is the fault's id, its severity, its owner, the list it stands in, its file and what should change.
import fs from 'fs';
import path from 'path';
import { root, yaml, storyDir } from './roles.mjs';

const args = process.argv.slice(2);
const flag = name => { const at = args.indexOf(`--${name}`); return at < 0 ? null : args.splice(at, 2)[1]; };
const owner = flag('owner'), state = flag('state') ?? 'open', section = flag('section'), family = flag('family');
const dir = args[0] && storyDir(args[0]);
if (!dir) { console.error('usage: node scripts/faults.mjs <story> [--owner <role>] [--state open|fixed|declined] [--section <number>] [--family <id>]'); process.exit(2); }
const at = path.join(dir, '.plan', 'faults');
const lists = fs.existsSync(at) ? fs.readdirSync(at).filter(n => n.endsWith('.yaml')).sort() : [];
let count = 0;
for (const n of lists) {
  if (section && n !== `${section}.yaml`) continue;
  let doc;
  try { doc = yaml.load(fs.readFileSync(path.join(at, n), 'utf8')); } catch (e) { console.error(`${path.relative(root, path.join(at, n))} is not valid YAML: ${e.reason ?? e.message}`); process.exitCode = 1; continue; }
  for (const f of Array.isArray(doc) ? doc : []) {
    if (!f || (f.state ?? 'open') !== state || (owner && f.owner !== owner)) continue;
    if (family && f.family !== family && n !== `engine-${family}.yaml`) continue;
    count++;
    console.log(`${f.id}  ${f.severity ?? '?'}  ${f.owner ?? '?'}  faults/${n}\n  ${f.file ?? ''}${f.field ? ` (${f.field})` : ''}\n  ${String(f.new ?? '').replace(/\s+/g, ' ').slice(0, 300)}`);
  }
}
console.log(`${count} ${state} fault${count === 1 ? '' : 's'}${owner ? ` of ${owner}` : ''}`);
