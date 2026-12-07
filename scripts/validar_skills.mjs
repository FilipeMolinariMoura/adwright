// validar_skills.mjs: confere cada skill de skills/*/ e o pacote de plugin. Sem dependências; PASSA ou FALHA por skill.
// Por skill: frontmatter (name = pasta, description de 1 a 1000 caracteres), links relativos dos .md,
// caminhos ${CLAUDE_PLUGIN_ROOT}/... (aceita {a,b}), evals/evals.json válido com 3 casos ou mais.
// commands/ (description e argument-hint) e agents/ (name, description, tools, model): frontmatter obrigatório.
// short-description (metadata) obrigatória em cada skill, até 200 caracteres.
// No pacote: .claude-plugin/*.json válidos, com a mesma versão do package.json.
//
// uso: node scripts/validar_skills.mjs   (ou npm run validar). Sai com 1 se algo falhar.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SKILLS = path.join(RAIZ, 'skills');
const tty = process.stdout.isTTY && !process.env.NO_COLOR;
const cor = (c, s) => (tty ? `\x1b[${c}m${s}\x1b[0m` : s);

function mdsDe(dir) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...mdsDe(p));
    else if (e.name.endsWith('.md')) out.push(p);
  }
  return out;
}

function frontmatter(texto) {
  const m = texto.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) return null;
  const campos = {};
  const linhas = m[1].split(/\r?\n/);
  for (let i = 0; i < linhas.length; i++) {
    const k = linhas[i].match(/^([A-Za-z_-]+):\s*(.*)$/);
    if (!k) continue;
    let v = k[2].trim();
    if (/^[>|][+-]?$/.test(v)) { // bloco dobrado ou literal
      const partes = [];
      while (i + 1 < linhas.length && /^\s+\S/.test(linhas[i + 1])) partes.push(linhas[++i].trim());
      v = partes.join(' ');
    } else if (/^(".*"|'.*')$/.test(v)) v = v.slice(1, -1);
    campos[k[1]] = v;
  }
  return campos;
}

function expandirChaves(s) {
  const m = s.match(/\{([^{}]*)\}/);
  if (!m) return [s];
  return m[1].split(',').flatMap((alt) => expandirChaves(s.slice(0, m.index) + alt.trim() + s.slice(m.index + m[0].length)));
}

const semCodigo = (t) => t.replace(/^(```|~~~)[\s\S]*?^\1/gm, (b) => b.replace(/[^\n]/g, ' '));

function conferirMd(arq, erros) {
  const rel = path.relative(RAIZ, arq);
  const texto = fs.readFileSync(arq, 'utf8');
  // links relativos [txt](caminho), fora de blocos de código
  for (const m of semCodigo(texto).replace(/`[^`\n]*`/g, (c) => ' '.repeat(c.length)).matchAll(/\[[^\]\n]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g)) {
    let alvo = m[1].replace(/^<|>$/g, '');
    if (/^([a-z][a-z0-9+.-]*:|#|\/\/)/i.test(alvo) || alvo.includes('${')) continue;
    alvo = decodeURIComponent(alvo.split('#')[0].split('?')[0]);
    if (!alvo) continue;
    if (!fs.existsSync(path.resolve(path.dirname(arq), alvo))) erros.push(`${rel}: link quebrado (${m[1]})`);
  }
  // caminhos ${CLAUDE_PLUGIN_ROOT}/...
  for (const m of texto.matchAll(/\$\{CLAUDE_PLUGIN_ROOT\}\/([^\s`"'()\[\]|<>]+)/g)) {
    const bruto = m[1].replace(/[.,;:!?]+$/, '');
    if (/[*$]|\.\.\./.test(bruto)) continue; // curinga ou espaço reservado
    for (const c of expandirChaves(bruto)) {
      if (!fs.existsSync(path.join(RAIZ, c))) erros.push(`${rel}: caminho inexistente \${CLAUDE_PLUGIN_ROOT}/${c}`);
    }
  }
}

function conferirSkill(nome) {
  const dir = path.join(SKILLS, nome);
  const erros = [];
  const skillMd = path.join(dir, 'SKILL.md');
  const fm = frontmatter(fs.readFileSync(skillMd, 'utf8'));
  if (!fm) erros.push('SKILL.md: sem frontmatter (--- ... ---)');
  else {
    if (fm.name !== nome) erros.push(`SKILL.md: name "${fm.name ?? ''}" diferente da pasta "${nome}"`);
    const d = (fm.description || '').length;
    if (d < 1 || d > 1000) erros.push(`SKILL.md: description com ${d} caracteres (precisa de 1 a 1000)`);
    const sd = (fs.readFileSync(skillMd, 'utf8').match(/^---[\s\S]*?^[ \t]+short-description:[ \t]*(.*)$/m) || [])[1];
    const curta = (sd || '').trim().replace(/^(["'])(.*)\1$/, '$2');
    if (!curta) erros.push('SKILL.md: sem metadata.short-description (obrigatória, até 200 caracteres)');
    else if (curta.length > 200) erros.push(`SKILL.md: metadata.short-description com ${curta.length} caracteres (máximo 200)`);
  }
  for (const md of mdsDe(dir)) conferirMd(md, erros);
  const ev = path.join(dir, 'evals', 'evals.json');
  if (!fs.existsSync(ev)) erros.push('evals/evals.json: não existe');
  else {
    try {
      const j = JSON.parse(fs.readFileSync(ev, 'utf8'));
      const casos = Array.isArray(j) ? j : j.evals;
      if (!Array.isArray(casos) || casos.length < 3) erros.push(`evals/evals.json: ${Array.isArray(casos) ? casos.length : 0} caso(s), precisa de 3 ou mais`);
    } catch (e) { erros.push(`evals/evals.json: JSON inválido (${e.message})`); }
  }
  return erros;
}

function conferirPacote() {
  const erros = [];
  const versao = JSON.parse(fs.readFileSync(path.join(RAIZ, 'package.json'), 'utf8')).version;
  const pasta = path.join(RAIZ, '.claude-plugin');
  const jsons = fs.existsSync(pasta) ? fs.readdirSync(pasta).filter((f) => f.endsWith('.json')) : [];
  if (!jsons.length) erros.push('.claude-plugin: sem arquivos .json');
  for (const f of jsons) {
    try {
      const j = JSON.parse(fs.readFileSync(path.join(pasta, f), 'utf8'));
      const versoes = [j.version, j.metadata?.version, ...(j.plugins || []).map((p) => p.version)].filter((v) => v !== undefined);
      for (const v of versoes) if (v !== versao) erros.push(`.claude-plugin/${f}: versão ${v} diferente do package.json (${versao})`);
      if (f === 'plugin.json' && j.version === undefined) erros.push(`.claude-plugin/${f}: sem version`);
    } catch (e) { erros.push(`.claude-plugin/${f}: JSON inválido (${e.message})`); }
  }
  return erros;
}

// commands/*.md e agents/*.md: frontmatter obrigatório (comando: description e argument-hint; agente: name = arquivo, description, tools, model)
function conferirPastaMd(pasta, campos, nomeIgualArquivo) {
  const dir = path.join(RAIZ, pasta), erros = [];
  const arqs = fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => f.endsWith('.md')).sort() : [];
  if (!arqs.length) erros.push(`${pasta}/: nenhum .md`);
  for (const f of arqs) {
    const arq = path.join(dir, f), fm = frontmatter(fs.readFileSync(arq, 'utf8'));
    if (!fm) { erros.push(`${pasta}/${f}: sem frontmatter (--- ... ---)`); continue; }
    for (const c of campos) if (!(c in fm) || (c !== 'argument-hint' && !fm[c])) erros.push(`${pasta}/${f}: frontmatter sem "${c}"`);
    if (nomeIgualArquivo && fm.name && fm.name !== f.replace(/\.md$/, '')) erros.push(`${pasta}/${f}: name "${fm.name}" diferente do arquivo`);
    conferirMd(arq, erros);
  }
  return erros;
}

const nomes = fs.readdirSync(SKILLS, { withFileTypes: true })
  .filter((e) => e.isDirectory() && fs.existsSync(path.join(SKILLS, e.name, 'SKILL.md'))).map((e) => e.name).sort();
const itens = [...nomes.map((n) => [n, conferirSkill(n)]), ['plugin (.claude-plugin)', conferirPacote()],
  ['commands/', conferirPastaMd('commands', ['description', 'argument-hint'], false)],
  ['agents/', conferirPastaMd('agents', ['name', 'description', 'tools', 'model'], true)]];
if (!nomes.length) itens.push(['skills/', ['nenhuma skill com SKILL.md']]);
let falhas = 0;
for (const [nome, erros] of itens) {
  console.log(`${erros.length ? cor(31, 'FALHA') : cor(32, 'PASSA')}  ${nome}`);
  for (const e of erros) console.log(`        ${e}`);
  if (erros.length) falhas++;
}
console.log(`\n${itens.length - falhas} de ${itens.length} passam.`);
process.exit(falhas ? 1 : 0);
