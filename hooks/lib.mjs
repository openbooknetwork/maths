// What the hooks share. A hook reads one JSON object on its standard input. It finds the repo from its own path,
// since an agent that works in ../hesap runs it from there.
import fs from 'fs';
import path from 'path';
import { spawnSync } from 'child_process';
import { fileURLToPath } from 'url';

export const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const input = () => { try { return JSON.parse(fs.readFileSync(0, 'utf8')); } catch { return {}; } };
// run a command of the book from the repo root, and return what it printed
export function run(command, args, timeout = 60000) {
  const r = spawnSync(command, args, { cwd: root, encoding: 'utf8', timeout });
  return { ok: r.status === 0, out: `${r.stdout ?? ''}${r.stderr ?? ''}`.trim() };
}
// hand a reason back to the model: the tool call is refused, or the agent keeps working
export function refuse(reason) { process.stderr.write(reason + '\n'); process.exit(2); }
