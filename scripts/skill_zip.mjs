#!/usr/bin/env node
// Gera dist/skills-zip/<skill>.zip para subir no Claude.ai (Customize > Skills > enviar skill).
// Formato oficial (support.claude.com/en/articles/12512198): a pasta da skill é a raiz do zip
// (<skill>/SKILL.md), nome da pasta = name do SKILL.md (até 64 caracteres), description até 200 caracteres.
// Lê skills/* de forma dinâmica. Uso: node scripts/skill_zip.mjs [--so <skill>]
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { fileURLToPath } from 'node:url';

const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SAIDA = path.join(RAIZ, 'dist', 'skills-zip');
const IGNORAR = new Set(['evals', '__pycache__', '.git', '.DS_Store', 'node_modules']);
const MAX_NOME = 64, MAX_DESC = 200;

const tabela = Array.from({ length: 256 }, (_, n) => { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; return c >>> 0; });
const crc32 = (b) => { let c = 0xFFFFFFFF; for (const x of b) c = tabela[(c ^ x) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };

function arquivos(dir, base = dir) {
  const r = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true }).sort((a, b) => a.name.localeCompare(b.name))) {
    if (IGNORAR.has(e.name) || e.name.endsWith('.pyc')) continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) r.push(...arquivos(p, base));
    else if (e.isFile()) r.push(p);
  }
  return r;
}

function montarZip(entradas) {   // [{nome, dados}]
  const locais = [], centrais = []; let desloc = 0;
  for (const { nome, dados } of entradas) {
    const n = Buffer.from(nome, 'utf8'), comp = zlib.deflateRawSync(dados, { level: 9 }), crc = crc32(dados);
    const l = Buffer.alloc(30); l.writeUInt32LE(0x04034b50, 0); l.writeUInt16LE(20, 4); l.writeUInt16LE(0x0800, 6); l.writeUInt16LE(8, 8);
    l.writeUInt16LE(0, 10); l.writeUInt16LE(0x21, 12); l.writeUInt32LE(crc, 14); l.writeUInt32LE(comp.length, 18); l.writeUInt32LE(dados.length, 22); l.writeUInt16LE(n.length, 26);
    const c = Buffer.alloc(46); c.writeUInt32LE(0x02014b50, 0); c.writeUInt16LE(20, 4); c.writeUInt16LE(20, 6); c.writeUInt16LE(0x0800, 8); c.writeUInt16LE(8, 10);
    c.writeUInt16LE(0, 12); c.writeUInt16LE(0x21, 14); c.writeUInt32LE(crc, 16); c.writeUInt32LE(comp.length, 20); c.writeUInt32LE(dados.length, 24); c.writeUInt16LE(n.length, 28);
    c.writeUInt32LE(0o100644 << 16 >>> 0, 38); c.writeUInt32LE(desloc, 42);
    locais.push(l, n, comp); centrais.push(c, n); desloc += 30 + n.length + comp.length;
  }
  const cd = Buffer.concat(centrais), fim = Buffer.alloc(22);
  fim.writeUInt32LE(0x06054b50, 0); fim.writeUInt16LE(entradas.length, 8); fim.writeUInt16LE(entradas.length, 10); fim.writeUInt32LE(cd.length, 12); fim.writeUInt32LE(desloc, 16);
  return Buffer.concat([...locais, cd, fim]);
}

// lê name e description do frontmatter (aceita linha única, aspas e blocos > ou |)
function frontmatter(texto) {
  const m = texto.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) return null;
  const linhas = m[1].split(/\r?\n/), campos = {};
  for (let i = 0; i < linhas.length; i++) {
    const k = linhas[i].match(/^([\w-]+):\s*(.*)$/);
    if (!k) continue;
    let v = k[2];
    if (/^[>|][+-]?$/.test(v)) { const bloco = []; while (i + 1 < linhas.length && /^\s+\S/.test(linhas[i + 1])) bloco.push(linhas[++i].trim()); v = bloco.join(' '); }
    campos[k[1]] = v.replace(/^(["'])(.*)\1$/, '$2');
  }
  return { campos, bloco: m[0] };
}
function cortar(d, max) {
  if (d.length <= max) return d;
  const c = d.slice(0, max - 1), esp = c.lastIndexOf(' ');
  return (esp > max * 0.6 ? c.slice(0, esp) : c).replace(/[ ,;:.]+$/, '') + '…';
}

const a = process.argv.slice(2), so = a.includes('--so') ? a[a.indexOf('--so') + 1] : null;
const base = path.join(RAIZ, 'skills');
const nomes = fs.readdirSync(base, { withFileTypes: true }).filter((e) => e.isDirectory() && fs.existsSync(path.join(base, e.name, 'SKILL.md'))).map((e) => e.name).sort();
if (so && !nomes.includes(so)) { console.error(`não achei a skill "${so}". Skills: ${nomes.join(', ')}`); process.exit(1); }
fs.mkdirSync(SAIDA, { recursive: true });
for (const f of fs.readdirSync(SAIDA)) if (f.endsWith('.zip') && (!so || f === `${so}.zip`)) fs.rmSync(path.join(SAIDA, f));

let erros = 0;
for (const nome of nomes.filter((n) => !so || n === so)) {
  const dir = path.join(base, nome);
  let skill = fs.readFileSync(path.join(dir, 'SKILL.md'), 'utf8');
  const fm = frontmatter(skill), avisos = [];
  if (!fm || !fm.campos.name || !fm.campos.description) { console.error(`x ${nome}: SKILL.md sem name/description no frontmatter; pulada`); erros++; continue; }
  if (fm.campos.name !== nome) avisos.push(`name "${fm.campos.name}" difere da pasta "${nome}"`);
  if (nome.length > MAX_NOME) avisos.push(`nome com mais de ${MAX_NOME} caracteres`);
  const desc = fm.campos.description;
  const curta = (fm.bloco.match(/^[ \t]+short-description:\s*(.*)$/m) || [])[1]?.trim().replace(/^(["'])(.*)\1$/, '$2');
  if (curta) {   // metadata.short-description (até 200 caracteres) vira a description do zip; a longa fica só no repositório
    if (curta.length > MAX_DESC) { console.error(`x ${nome}: metadata.short-description com ${curta.length} caracteres (limite ${MAX_DESC}); pulada`); erros++; continue; }
    skill = skill.replace(fm.bloco, `---\nname: ${fm.campos.name}\ndescription: ${JSON.stringify(curta)}\n---`);
  } else if (desc.length > MAX_DESC) {   // o Claude.ai recusa descrição acima de 200 caracteres: no zip vai a versão cortada
    const nova = cortar(desc, MAX_DESC);
    skill = skill.replace(fm.bloco, `---\nname: ${fm.campos.name}\ndescription: ${JSON.stringify(nova)}\n---`);
    avisos.push(`description cortada de ${desc.length} para ${nova.length} caracteres (limite do Claude.ai); o SKILL.md do repositório não muda`);
  }
  const entradas = [{ nome: `${nome}/SKILL.md`, dados: Buffer.from(skill, 'utf8') }];
  for (const f of arquivos(dir)) {
    const rel = path.relative(dir, f).split(path.sep).join('/');
    if (rel !== 'SKILL.md') entradas.push({ nome: `${nome}/${rel}`, dados: fs.readFileSync(f) });
  }
  const zip = montarZip(entradas), alvo = path.join(SAIDA, `${nome}.zip`);
  fs.writeFileSync(alvo, zip);
  console.log(`ok ${nome}.zip  ${entradas.length} arquivo(s)  ${(zip.length / 1024).toFixed(1)} KB${avisos.map((x) => `\n   aviso: ${x}`).join('')}`);
}
console.log(`\nZips em ${path.relative(process.cwd(), SAIDA) || SAIDA}. No Claude.ai: Customize > Skills > enviar o .zip e ativar a skill.`);
process.exit(erros ? 1 : 0);
