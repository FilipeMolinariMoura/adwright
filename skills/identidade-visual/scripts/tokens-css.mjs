// uso: node tokens-css.mjs <marca.json|tokens.json> [saida.css]
import fs from 'node:fs';
const [src, out] = process.argv.slice(2);
if (!src) { console.error('uso: node tokens-css.mjs <tokens.json> [saida.css]'); process.exit(1); }
const t = JSON.parse(fs.readFileSync(src, 'utf8'));
const kebab = (s) => s.replace(/([A-Z0-9])/g, (m) => '-' + m.toLowerCase());
const linhas = [];
const walk = (obj, prefixo) => {
  for (const [k, v] of Object.entries(obj || {})) {
    if (v && typeof v === 'object' && !Array.isArray(v)) walk(v, `${prefixo}-${kebab(k)}`);
    else if (typeof v === 'string' || typeof v === 'number') linhas.push(`  ${prefixo}-${kebab(k)}: ${v};`);
  }
};
for (const grupo of ['cores', 'fontes', 'espaco', 'raios', 'sombras', 'movimento']) walk(t[grupo], `--${grupo}`);
const css = `:root {\n${linhas.join('\n')}\n}\n`;
if (out) fs.writeFileSync(out, css); else process.stdout.write(css);
