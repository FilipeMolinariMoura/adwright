<div align="center">

[English](README.md) · **Português (Brasil)**

# Fábrica de Criativos

**Skills que transformam um pedido num anúncio em vídeo vertical pronto: roteiro, voz, imagem, edição, som, crítica e entrega, tudo em código.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Version 4.0.0](https://img.shields.io/badge/version-4.0.0-FF6B4A.svg)](CHANGELOG.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg)](.claude-plugin/plugin.json)
[![CI](https://github.com/FilipeMolinariMoura/fabrica-de-criativos/actions/workflows/ci.yml/badge.svg)](https://github.com/FilipeMolinariMoura/fabrica-de-criativos/actions/workflows/ci.yml)

<img src="exemplos/divulgacao/preview/divulgacao.gif" width="300" alt="Anúncio vertical feito com a biblioteca">

</div>

## Por que

- **Todo quadro é código.** Cada cena é função pura do tempo: mudou o roteiro, o filme se reorganiza.
- **Tudo preso à palavra falada.** Cortes, legendas, efeitos e batidas caem no começo audível da palavra.
- **Qualidade medida, não opinada.** Portões numéricos de voz, som, tela e crítica decidem o que vai ao ar.

## Início rápido

**A. Como plugin do Claude Code**

```text
/plugin marketplace add FilipeMolinariMoura/fabrica-de-criativos
/plugin install fabrica-de-criativos@fabrica-de-criativos
```

Depois peça o anúncio em linguagem natural. A skill `fabrica` escolhe o caminho.

**B. Por clone**

```bash
git clone https://github.com/FilipeMolinariMoura/fabrica-de-criativos.git
cd fabrica-de-criativos
npm install
node fabrica.mjs verificar   # confere o que está instalado e o que falta
node fabrica.mjs demo        # exemplo 2D de ponta a ponta com a voz gratuita
node fabrica.mjs skills      # instala as skills no seu agente
```

## Galeria

| | | |
|---|---|---|
| <img src="exemplos/demo/preview/demo.gif" width="220" alt="demo"> | <img src="exemplos/divulgacao/preview/divulgacao.gif" width="220" alt="divulgacao"> | <img src="exemplos/bancada/preview/bancada.gif" width="220" alt="bancada"> |
| [`demo`](exemplos/demo/) exemplo 2D, voz gratuita, roda em minutos | [`divulgacao`](exemplos/divulgacao/) filme de divulgação do projeto | [`bancada`](exemplos/bancada/) filme de produto 3D fotorrealista, 35 s, 60 fps |

## As 12 skills

| Skill | Frente | O que faz |
|---|---|---|
| [`fabrica`](skills/fabrica/SKILL.md) | porta de entrada | lê a intenção e monta o caminho entre as skills |
| [`roteiro-e-copy`](skills/roteiro-e-copy/SKILL.md) | roteiro | gancho, estrutura, lote de roteiros e conferência de cópia |
| [`engenharia-reversa`](skills/engenharia-reversa/SKILL.md) | pesquisa | transforma um anúncio de referência em números, molde e clone fiel, depois numa versão melhor |
| [`voz-dirigida`](skills/voz-dirigida/SKILL.md) | voz | texto dirigido, tomadas em lote, régua de entonação, nota e pronúncia |
| [`edicao`](skills/edicao/SKILL.md) | edição | cortes presos às palavras, ritmo, legenda, câmera e gancho |
| [`motion-2d`](skills/motion-2d/SKILL.md) | imagem | tipografia cinética e cenas em canvas |
| [`3d-fotorrealista`](skills/3d-fotorrealista/SKILL.md) | imagem | filmes de produto fotorrealistas em three.js com path tracing |
| [`som`](skills/som/SKILL.md) | som | trilha, efeitos, sidechain e mixagem em −14 LUFS |
| [`critica-e-qualidade`](skills/critica-e-qualidade/SKILL.md) | qualidade | críticos independentes, rubricas, medidores e nota mínima 8 |
| [`variacoes-em-lote`](skills/variacoes-em-lote/SKILL.md) | escala | um molde para N filmes, com travas |
| [`identidade-visual`](skills/identidade-visual/SKILL.md) | marca | kit de marca, tokens e componentes |
| [`entrega`](skills/entrega/SKILL.md) | entrega | formatos por plataforma, zonas seguras e checagem final |

## Receitas por intenção

Comece pela `fabrica`: ela lê o pedido e monta o caminho.

| Intenção | Sequência de skills |
|---|---|
| Anúncio novo, sem referência | roteiro-e-copy, voz-dirigida, (identidade-visual sem kit de marca), motion-2d ou 3d-fotorrealista, edicao, som, critica-e-qualidade, entrega |
| "Igual a este vídeo" / clone | engenharia-reversa, roteiro-e-copy (molde), voz-dirigida, motion-2d ou 3d-fotorrealista, edicao, som, critica-e-qualidade, variacoes-em-lote, entrega |
| Lote de roteiros (10, 30, 100) | roteiro-e-copy (moldes x eixos), engenharia-reversa se houver referências, voz-dirigida (lote), variacoes-em-lote, critica-e-qualidade (por amostra), entrega |
| Reels orgânico, UGC, depoimento, explicativo | roteiro-e-copy, voz-dirigida, edicao, motion-2d, som, critica-e-qualidade, entrega |
| Filme de lançamento, cara de foto de produto | roteiro-e-copy, identidade-visual, 3d-fotorrealista, edicao, som, critica-e-qualidade, entrega |
| Tipografia cinética | roteiro-e-copy, voz-dirigida, motion-2d, edicao, som, critica-e-qualidade |
| Só a voz | voz-dirigida |
| Só música, efeitos ou mix | som, depois critica-e-qualidade |
| Revisar um filme pronto | critica-e-qualidade |
| Kit de marca, tokens, componentes | identidade-visual |
| Mais versões de um filme aprovado | variacoes-em-lote, critica-e-qualidade (amostra), entrega |
| Formatos, zonas seguras, checagem final | entrega |

## Como funciona

Cada etapa grava um arquivo que a próxima lê, então qualquer etapa se refaz sozinha. Em cada STOP o agente mostra o material e espera o seu ok.

```mermaid
flowchart LR
    A[Briefing] --> B[Roteiro]
    B --> S1{{"STOP 1: roteiro aprovado"}}
    S1 --> C[Voz]
    C --> S2{{"STOP 2: amostra de tom aprovada"}}
    S2 --> D[Imagem: 2D ou 3D]
    D --> S3{{"STOP 3: quadros de estilo aprovados"}}
    S3 --> E[Edição]
    E --> F[Som]
    F --> G[Crítica]
    G --> S4{{"STOP 4: prévia aprovada"}}
    S4 --> H[Entrega 60 fps]
```

## Portões de qualidade

| Área | Limiar |
|---|---|
| Voz | 4,6 a 5,2 sílabas/s; faixa de 13 a 16 semitons (p5 a p95); nota mínima 85, fidelidade ≥ 0,95, pronúncia OK |
| Som | −14 LUFS integrado, pico real ≤ −1 dBTP; efeitos no máximo 12 dB abaixo da voz |
| Edição | toda cena e palavra na tela presas à palavra falada; nenhum trecho parado acima de 0,5 s |
| Tela 9:16 | 1080×1920; nada importante nos 380 px de baixo nem na faixa de cima; margem lateral ≥ 60 px |
| Crítica | dois críticos independentes; nada vai ao ar abaixo de 8 em qualquer critério; uma rodada de correção por versão |
| Cópia | nenhuma sequência de 4 ou mais palavras igual à referência |

Cada skill lista seus portões, com o comando que mede cada um.

## Caminho gratuito e caminho pago

- **Gratuito:** modelos abertos, voz local, Chromium e FFmpeg, sem assinatura: [docs/03](docs/03-trilha-gratuita.md).
- **Pago:** vozes de locutor e música produzida, opcionais: [docs/04](docs/04-trilha-paga.md).

## Docs

O manual completo está em [docs/README.md](docs/README.md).

## Contribuindo

Issues e pull requests são bem-vindos. Leia o [CONTRIBUTING.md](CONTRIBUTING.md) e o [Código de Conduta](CODE_OF_CONDUCT.md). Para relatar uma vulnerabilidade, veja o [SECURITY.md](SECURITY.md).

## Licença

Código sob [MIT](LICENSE); documentação sob [LICENSE-docs.md](LICENSE-docs.md).

## Como citar

Veja o [CITATION.cff](CITATION.cff), ou:

```bibtex
@software{molinari_fabrica_de_criativos_2026,
  author  = {Molinari, Filipe},
  title   = {Fábrica de Criativos},
  year    = {2026},
  version = {4.0.0},
  url     = {https://github.com/FilipeMolinariMoura/fabrica-de-criativos}
}
```
