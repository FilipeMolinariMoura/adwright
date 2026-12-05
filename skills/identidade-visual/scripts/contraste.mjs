// uso: node contraste.mjs <tokens.json> : confere os pares texto/fundo (WCAG, mínimo 4,5:1)
import fs from 'node:fs';
const t = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const lum = (hex) => {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
    .map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
const razao = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
const K = t.cores;
const pares = (t.pares || [['tinta', 'papel'], ['tinta2', 'papel'], ['texto', 'escuro'], ['destaque', 'papel'], ['destaque', 'escuro']])
  .filter(([a, b]) => K[a] && K[b]);
let falhou = 0;
for (const [a, b] of pares) {
  const r = razao(K[a], K[b]);
  const ok = r >= 4.5;
  if (!ok) falhou++;
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${a} sobre ${b}: ${r.toFixed(2)}:1`);
}
process.exit(falhou ? 1 : 0);
