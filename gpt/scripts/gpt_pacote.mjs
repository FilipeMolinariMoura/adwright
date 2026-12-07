#!/usr/bin/env node
// Gera dist/gpt-knowledge/ com os arquivos de conhecimento do GPT personalizado.
// Limites oficiais (help.openai.com, "Creating a GPT" e "File Uploads FAQ"): até 20 arquivos por GPT,
// até 512 MB por arquivo e 2 milhões de tokens por arquivo de texto.
// Lê skills/* de forma dinâmica: um arquivo por skill (SKILL.md + references/*.md); se passar do limite de
// arquivos, junta as menores. Também confere o limite de caracteres de gpt/instructions.md.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const SAIDA = path.join(RAIZ, 'dist', 'gpt-knowledge');
const MAX_ARQUIVOS = 20, MAX_BYTES = 512 * 1024 * 1024, MAX_TOKENS = 2_000_000;
const LIMITE_INSTRUCOES = 8000;   // o editor de GPTs corta nesse tamanho; a página oficial não publica o número, então fica a margem
const ENTRADA = ['comecar', 'adwright', 'fabrica'];   // skills de entrada vêm primeiro, se existirem

const base = path.join(RAIZ, 'skills');
const nomes = fs.readdirSync(base, { withFileTypes: true }).filter((e) => e.isDirectory() && fs.existsSync(path.join(base, e.name, 'SKILL.md'))).map((e) => e.name)
  .sort((a, b) => (ENTRADA.indexOf(a) + 1 || 99) - (ENTRADA.indexOf(b) + 1 || 99) || a.localeCompare(b));
if (!nomes.length) { console.error('nenhuma skill em skills/'); process.exit(1); }

function md(dir) {   // .md de references/ (e de scripts/ não: o GPT não roda scripts)
  const r = path.join(dir, 'references');
  if (!fs.existsSync(r)) return [];
  const out = [];
  const andar = (d) => { for (const e of fs.readdirSync(d, { withFileTypes: true }).sort((a, b) => a.name.localeCompare(b.name))) { const p = path.join(d, e.name); if (e.isDirectory()) andar(p); else if (e.name.endsWith('.md')) out.push(p); } };
  andar(r); return out;
}
const desc = (t) => { const m = t.match(/^description:\s*(?:[>|][+-]?\s*\n((?:[ \t]+.*\n?)+)|(.*))/m); return ((m && (m[1] || m[2])) || '').replace(/\s+/g, ' ').replace(/^(["'])(.*)\1$/, '$2').trim(); };

const blocos = nomes.map((nome) => {
  const dir = path.join(base, nome), skill = fs.readFileSync(path.join(dir, 'SKILL.md'), 'utf8');
  let t = `# SKILL: ${nome}\n\n${skill.trim()}\n`;
  for (const f of md(dir)) t += `\n\n---\n## Referência: ${nome}/${path.relative(path.join(dir, 'references'), f).split(path.sep).join('/')}\n\n${fs.readFileSync(f, 'utf8').trim()}\n`;
  return { nomes: [nome], texto: t, descricao: desc(skill) };
});

const indice = `# Índice das skills (leia primeiro)

Cada arquivo de conhecimento reúne uma skill: o SKILL.md e as suas referências. Quando o pedido tocar um tema abaixo, consulte o arquivo correspondente. Os comandos citados (node fabrica.mjs ..., uv run scripts/...) rodam na máquina da pessoa, não aqui: você os explica e a pessoa os executa.

${nomes.map((n, i) => `- ${n}: ${blocos[i].descricao.slice(0, 220)}`).join('\n')}
`;

// junta as menores até caber em MAX_ARQUIVOS (o índice ocupa 1)
let grupos = blocos.slice();
while (grupos.length + 1 > MAX_ARQUIVOS) {
  let i = 0, menor = Infinity;
  for (let k = 0; k < grupos.length - 1; k++) { const s = grupos[k].texto.length + grupos[k + 1].texto.length; if (s < menor) { menor = s; i = k; } }
  grupos.splice(i, 2, { nomes: [...grupos[i].nomes, ...grupos[i + 1].nomes], texto: grupos[i].texto + '\n\n' + grupos[i + 1].texto, descricao: '' });
}

fs.rmSync(SAIDA, { recursive: true, force: true });
fs.mkdirSync(SAIDA, { recursive: true });
const saida = [{ nome: '00-indice.md', texto: indice }];
grupos.forEach((g, i) => saida.push({ nome: `${String(i + 1).padStart(2, '0')}-${g.nomes.length === 1 ? g.nomes[0] : g.nomes[0] + '-e-mais'}.md`, texto: g.texto }));

let problemas = 0;
for (const s of saida) {
  fs.writeFileSync(path.join(SAIDA, s.nome), s.texto);
  const bytes = Buffer.byteLength(s.texto), tokens = Math.ceil(bytes / 3);
  if (bytes > MAX_BYTES || tokens > MAX_TOKENS) problemas++;
  console.log(`${s.nome.padEnd(40)} ${(bytes / 1024).toFixed(1).padStart(7)} KB  ~${tokens} tokens`);
}
const total = saida.reduce((a, s) => a + Buffer.byteLength(s.texto), 0);
console.log(`\n${saida.length} arquivo(s) (limite ${MAX_ARQUIVOS}), ${(total / 1024).toFixed(1)} KB no total (limite por arquivo 512 MB, 2 mi de tokens).`);

const ins = path.join(RAIZ, 'gpt', 'instructions.md');
if (fs.existsSync(ins)) {
  const n = fs.readFileSync(ins, 'utf8').length;
  console.log(`gpt/instructions.md: ${n} caracteres (limite adotado ${LIMITE_INSTRUCOES}) ${n <= LIMITE_INSTRUCOES ? 'ok' : 'ACIMA DO LIMITE'}`);
  if (n > LIMITE_INSTRUCOES) problemas++;
}
if (saida.length > MAX_ARQUIVOS) problemas++;
console.log(`Saída: ${SAIDA}`);
process.exit(problemas ? 1 : 0);
