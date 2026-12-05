// Lists, by path, every file an agent reads before it starts, so it reads them together in one turn.
//   node scripts/start.mjs <story> <role> <section number|all> [--family <id>] [--scene <family/scene>] [--lang <code>]
// An agent's whole context is sent again on every turn, so ten files read in ten turns cost far more than the same
// files read in one. A long file is cut to the part the role works from, into .cache/start/<story>/, which git
// leaves out: the section's part of the digest and of the terms, the brief with and without its "Engine" part, the
// Header of every section plan, and the parts of a note the role's definition names. A cut is for reading, and an
// edit goes to the file it was cut from. A file that does not exist yet is left out. It changes no file of the story.
import fs from 'fs';
import path from 'path';
import { root, ROLES, storyDir } from './roles.mjs';

const stop = message => { console.error(message); process.exit(2); };
const args = process.argv.slice(2);
const flag = name => { const at = args.indexOf(`--${name}`); return at < 0 ? null : args.splice(at, 2)[1] ?? stop(`--${name} takes a value`); };
const family = flag('family'), scene = flag('scene'), lang = flag('lang');
const [story, role, section] = args;
const KNOWN = [...Object.keys(ROLES), 'overseer'];
if (!story || !role || !section) stop('usage: node scripts/start.mjs <story> <role> <section number|all> [--family <id>] [--scene <family/scene>] [--lang <code>]');
if (!KNOWN.includes(role)) stop(`${role} is no role of the pipeline: ${KNOWN.join(', ')}`);
if (!/^(\d{3}|all)$/.test(section)) stop(`${section} is no section: give its three digits, such as 020, or all`);
const dir = storyDir(story);
if (!dir) stop(`no story folder content/${story} with a story.yaml`);
const scope = ROLES[role]?.scope;
if (scope === 'section' && section === 'all') stop(`${role} works on one section: give its three digits`);
if (scope === 'family' && !family) stop(`${role} works on one family: add --family <id>`);
if (scope === 'lang' && !lang) stop(`${role} works in one language: add --lang <code>`);

process.chdir(root);
const rel = f => path.relative(root, f);
const plan = rel(path.join(dir, '.plan')), pagesDir = rel(path.join(dir, 'pages'));
const CUTS = path.join('.cache', 'start', story);
fs.mkdirSync(CUTS, { recursive: true });
const read = f => fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : '';

// the part of a markdown text under each heading that passes the test, up to the next heading of its level or above
function parts(text, test) {
  const lines = text.split('\n'), out = [];
  let level = 0;
  for (const line of lines) {
    const head = line.match(/^(#+)\s+(.*)$/);
    if (head && level && head[1].length <= level) level = 0;
    if (head && !level && test(head[2].trim(), head[1].length)) level = head[1].length;
    if (level) out.push(line);
  }
  return out.join('\n').trim();
}
const titled = (...titles) => t => titles.some(x => t.replace(/[`*]/g, '').toLowerCase().startsWith(x.toLowerCase()));
const cut = (name, text, from) => {
  if (!text.trim()) return null;
  const file = path.join(CUTS, name);
  fs.writeFileSync(file, `<!-- cut from ${from} by scripts/start.mjs, for reading: edit ${from} itself -->\n\n${text}\n`);
  return file;
};

// the section plans in order, and the pages each one's Contract names
const planFiles = fs.existsSync(plan) ? fs.readdirSync(plan).filter(n => /^\d{3}-.*\.md$/.test(n)).sort().map(n => path.join(plan, n)) : [];
const planOf = number => planFiles.find(f => path.basename(f).startsWith(`${number}-`)) ?? null;
// a page is named in the Contract by its folder, `<number>-<page id>`, in backticks
const planNames = new Set(planFiles.map(f => path.basename(f, '.md')));
const pageIds = file => [...new Set([...parts(read(file), titled('Contract')).matchAll(/`(\d{3}-[a-z0-9]+(?:-[a-z0-9]+)*)`/g)].map(m => m[1]))].filter(id => !planNames.has(id));
const pageFiles = (file, names) => pageIds(file).flatMap(id => names.map(n => path.join(pagesDir, id, n)));
const sceneOf = id => read(path.join(pagesDir, id, 'page.yaml')).match(/^\s*scene:\s*([\w/-]+)/m)?.[1] ?? '';
const usesEngine = file => pageIds(file).some(id => scene ? sceneOf(id) === scene : sceneOf(id).split('/')[0] === family);

const brief = path.join(plan, 'brief.md'), briefText = read(brief);
const engineAt = briefText.search(/^## Engine\b/m);
const cuts = {
  briefStory: () => cut('brief-story.md', engineAt < 0 ? briefText : briefText.slice(0, engineAt), brief),
  briefEngine: () => cut('brief-engine.md', engineAt < 0 ? '' : briefText.slice(engineAt), brief),
  briefSection: () => cut(`brief-${section}.md`, [parts(briefText, titled('Strategy')), parts(briefText, t => titled(section)(t) || titled('Challenges')(t))].join('\n\n'), brief),
  level: () => cut('level.md', briefText.match(/^- \*\*Level:\*\*[\s\S]*?(?=\n- \*\*|\n\n|$)/m)?.[0] ?? '', brief),
  research: () => cut(`research-${section}.md`, parts(read(path.join(plan, 'research.md')), titled(section)), path.join(plan, 'research.md')),
  terms: () => cut(`terms-${section}.md`, parts(read(path.join(plan, 'terms.md')), t => titled(section)(t) || titled('Rules')(t)), path.join(plan, 'terms.md')),
  headers: () => cut('headers.md', planFiles.map(f => `# ${path.basename(f)}\n\n${parts(read(f), titled('Header'))}`).join('\n\n'), `${plan}/<number>-<section id>.md`),
  shape: () => cut('release-shape.md', parts(read('specs/initial-release.md'), titled('The shape of a story', 'Pages that connect an idea to the world', 'Challenges')), 'specs/initial-release.md'),
  examples: () => cut('text-examples.md', parts(read('agents/text.md'), titled('What a text does', 'How long')), 'agents/text.md'),
  conventions: () => cut('text-conventions.md', parts(read('agents/text.md'), titled("The book's conventions")), 'agents/text.md'),
  words: () => cut('hesap-words.md', parts(read('../hesap/AGENTS.md'), titled('The words on a figure')), '../hesap/AGENTS.md'),
};

const p = name => path.join(plan, name);
const own = section === 'all' ? null : planOf(section);
const list = family ? `engine-${family}` : role === 'term-finder' ? `terms-${lang}` : section === 'all' ? 'story' : section;
const name = `${section}-${role}${family ? `-${family}` : lang ? `-${lang}` : ''}`;
const reports = filter => fs.existsSync(p('reports')) ? fs.readdirSync(p('reports')).filter(filter).sort().map(n => p(`reports/${n}`)) : [];
const everyPage = fs.existsSync(pagesDir) ? fs.readdirSync(pagesDir).filter(n => /^\d{3}-/.test(n)).sort() : [];
const sample = (first => first ? [`content/counting/pages/${first}/page.yaml`, `content/counting/pages/${first}/text/en.md`] : [])(fs.existsSync('content/counting/pages') ? fs.readdirSync('content/counting/pages').sort()[0] : null);
const enginePlans = family ? planFiles.filter(usesEngine) : [];
// an engine role builds from three parts of a plan, and from the pages that show its family or its scene
const engineCuts = () => enginePlans.map(f => cut(`engine-${path.basename(f)}`, parts(read(f), titled('Interactivity', 'Challenge', 'Contract')), f));
const enginePages = () => enginePlans.flatMap(pageIds).filter(id => scene ? sceneOf(id) === scene : sceneOf(id).split('/')[0] === family);
const kitap = 'node_modules/@openbooknetwork/kitap/agents';

const READS = {
  overseer: () => [['Notes', ['agents/overseer.md', 'agents/managing.md', 'agents/report.md']], ['The story', [p('rules.md'), p('decisions.md'), cuts.headers()]]],
  researcher: () => [['The story', [brief, p('research.md')]], ['The book', ['specs/subject-candidates.md', `specs/stories/${story}.md`]]],
  terms: () => [['Notes', ['agents/glossary.md', cuts.conventions()]], ['The story', [brief, p('research.md'), p('terms.md')]]],
  'engine-architect': () => [['Notes', ['../hesap/AGENTS.md']], ['The story', [brief, p('research.md'), p('terms.md')]]],
  'section-lead': () => [['Notes', ['agents/managing.md']], ['The section', [cuts.briefSection(), p(`decisions-${section}.md`), ...reports(n => n.startsWith(`${section}-`) && !n.includes('section-lead'))]]],
  'section-coordinator': () => [['Notes', [cuts.shape()]], ['The story', [brief, cuts.headers()]], ['The section', [cuts.research(), cuts.terms(), own, ...(own ? pageFiles(own, ['page.yaml']) : [])]]],
  'plan-checker': () => [['Notes', [cuts.examples(), cuts.shape()]], ['The story', [brief, cuts.headers()]], ['The section', [cuts.research(), cuts.terms(), own, ...(own ? pageFiles(own, ['page.yaml']) : [])]]],
  'section-writer': () => [['Notes', ['agents/text.md']], ['The story', [cuts.briefStory()]], ['The section', [cuts.research(), cuts.terms(), own, ...(own ? pageFiles(own, ['page.yaml', 'text/en.md']) : [])]], ['The layout of a page, and none of its sentences', sample]],
  'section-reviewer': () => [['Notes', ['agents/text.md']], ['The story', [cuts.briefStory(), cuts.headers()]], ['The section', [cuts.terms(), own, ...(own ? pageFiles(own, ['page.yaml', 'text/en.md']) : [])]]],
  'engine-lead': () => [['Notes', ['agents/managing.md']], ['The family', [cuts.briefEngine(), ...reports(n => n.endsWith(`-${family}.yaml`) && !n.includes('engine-lead'))]]],
  'engine-author': () => [['Notes', ['../hesap/AGENTS.md']], ['The family', [cuts.briefEngine(), ...engineCuts(), ...enginePages().map(id => path.join(pagesDir, id, 'page.yaml'))]]],
  'engine-verifier': () => [['Notes', ['../hesap/AGENTS.md']], ['The family', [cuts.briefEngine(), ...engineCuts(), ...enginePages().map(id => path.join(pagesDir, id, 'page.yaml'))]]],
  'story-auditor': () => [['Notes', [cuts.examples(), cuts.shape(), cuts.words()]], ['The story', [cuts.level(), p('research.md'), ...everyPage.flatMap(id => [path.join(pagesDir, id, 'page.yaml'), path.join(pagesDir, id, 'text/en.md')])]]],
  'term-finder': () => [['Notes', ['agents/translating.md', 'agents/glossary.md']], ['The language', [`i18n/terms/${lang}.yaml`, `i18n/terms/${lang}.urls`]]],
  translator: () => [['Notes', [`${kitap}/translator.md`, 'agents/translator.md', 'agents/translating.md', 'agents/text.md']], ['The language', [`i18n/terms/${lang}.yaml`]]],
  'translation-reviewer': () => [['Notes', [`${kitap}/translation-reviewer.md`, 'agents/translation-reviewer.md', 'agents/translating.md', 'agents/text.md']], ['The language', [`i18n/terms/${lang}.yaml`]]],
};

const groups = [
  ...(role === 'overseer' ? [] : [['Every agent', ['agents/report.md', p('rules.md'), p(`handoff/${role}${family ? `-${family}` : ''}.md`)]]]),
  ...READS[role](),
  ...(role === 'overseer' ? [] : [['Faults and fixes', [p(`faults/${list}.yaml`), p(`fixes/${list}.yaml`), p(`reports/${name}.yaml`)]]]),
];
const seen = new Set();
console.log('Read every file below in your next turn, one Read call each, all sent together.\n');
for (const [title, files] of groups) {
  const have = files.filter(f => f && !seen.has(f) && fs.existsSync(f) && fs.statSync(f).isFile());
  if (!have.length) continue;
  console.log(`${title}:`);
  for (const f of have) { seen.add(f); console.log(`  ${f}  (${read(f).split('\n').length} lines)`); }
}
const ids = (own ? pageIds(own) : scope === 'family' ? enginePages() : everyPage).map(id => id.replace(/^\d{3}-/, ''));
if (ids.length && role !== 'overseer') console.log(`\nPage ids, as kitap check and scripts/shots.mjs take them:\n  ${ids.join(' ')}`);
console.log(`\nYour report file: ${p(`reports/${name}.yaml`)}\nYour fault list and fix log: ${p(`faults/${list}.yaml`)}, ${p(`fixes/${list}.yaml`)}`);
