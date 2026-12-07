#!/usr/bin/env python3
"""Gera os SVGs e os tokens da marca Adwright (texto convertido em path).
Uso: python3 assets/brand/src/build_svgs.py   (depois: node scripts/brand_export.mjs)
Fonte: Inter (SIL OFL 1.1), em assets/brand/fonts/."""
import json, math, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
FONTS = os.path.join(OUT, "fonts")

# ---------- paleta ----------
BRAND = "#5B3DF5"; BRAND_HI = "#7A5CFF"; BRAND_LO = "#3F22D6"
ACCENT = "#FFB224"
INK = "#0A0A12"; WHITE = "#FFFFFF"
NEUTRAL = {"950": "#0A0A12", "900": "#12121C", "800": "#1C1C2A", "700": "#2C2C3E",
           "600": "#4A4A5E", "500": "#6B6B80", "400": "#9A9AAD", "300": "#C9C9D6",
           "200": "#E4E4EC", "100": "#F1F1F6", "50": "#F8F8FB", "0": "#FFFFFF"}

def lum(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x/12.92 if x <= .03928 else ((x+.055)/1.055)**2.4 for x in c]
    return .2126*c[0] + .7152*c[1] + .0722*c[2]
def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True); return round((la+.05)/(lb+.05), 2)

# ---------- texto -> path ----------
_fonts = {}
def font(w):
    if w not in _fonts: _fonts[w] = TTFont(os.path.join(FONTS, f"Inter-{w}.ttf"))
    return _fonts[w]
def text_path(s, x, y, size, weight="SemiBold", tracking=0.0):
    """retorna (d, largura). y = linha de base. tracking em em."""
    f = font(weight); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    k = size/upm; pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    cx = x
    for ch in s:
        g = cmap[ord(ch)]
        tp = TransformPen(pen, (k, 0, 0, -k, cx, y)); gs[g].draw(tp)
        cx += f["hmtx"][g][0]*k + tracking*size
    return pen.getCommands(), cx - x - tracking*size

# ---------- símbolo (grade 64) ----------
# "A" de pernas firmes (a peça) com a barra de claquete aberta no topo (o vídeo), em tiras
# inclinadas. A barra é a única parte em amarelo: funciona também em 1 cor, pois as tiras
# são separadas por vãos. Claquete + A = quem fabrica vídeo.
A_D = "M23.6 27H40.4L54 55H43.4L41 49H23L20.6 55H10Z M32 36L28.2 45H35.8Z"
def bar(fill, uid):
    x0, x1, yb, h, sh, gap, n = 10.0, 54.0, 23.0, 9.5, 4.6, 2.3, 4
    w = (x1-x0 - gap*(n-1) + 0) / n
    segs = ""
    for i in range(n):
        xl = x0 + i*(w+gap)
        pts = [(xl, yb), (xl+w, yb), (xl+w+sh, yb-h), (xl+sh, yb-h)]
        pts = [(min(max(px, x0), x1+sh), py) for px, py in pts]
        segs += "M" + "L".join(f"{px:.2f} {py:.2f}" for px, py in pts) + "Z"
    return f'<path fill="{fill}" transform="rotate(-7 {x0} {yb})" d="{segs}"/>'
def glyph_group(top_fill, bot_fill, uid):
    return f'<path fill="{bot_fill}" fill-rule="evenodd" d="{A_D}"/>' + bar(top_fill, uid)

def tile(uid, grad=True):
    return (f'<defs><linearGradient id="{uid}g" x1="8" y1="0" x2="56" y2="64" gradientUnits="userSpaceOnUse">'
            f'<stop stop-color="{BRAND_HI}"/><stop offset="1" stop-color="{BRAND_LO}"/></linearGradient>'
            f'<linearGradient id="{uid}s" x1="0" y1="0" x2="0" y2="64" gradientUnits="userSpaceOnUse">'
            f'<stop stop-color="#fff" stop-opacity=".28"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
            f'<rect width="64" height="64" rx="15" fill="url(#{uid}g)"/>'
            f'<rect x=".5" y=".5" width="63" height="63" rx="14.5" fill="none" stroke="url(#{uid}s)"/>')

def icon_inner(uid):
    return tile(uid) + "\n" + '<g transform="translate(0 0.5)">' + glyph_group(ACCENT, WHITE, uid) + '</g>'

def svg(w, h, body, vb=None, extra=""):
    vb = vb or f"0 0 {w} {h}"
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}" fill="none">{extra}\n{body}\n</svg>\n'
def write(name, s): open(os.path.join(OUT, name), "w").write(s)

# icon.svg (cor) + icon-mono.svg (1 cor, currentColor-free: preto) + icon-glyph (sem tile)
write("icon.svg", svg(64, 64, icon_inner("i")).replace('fill="none">', 'fill="none" role="img" aria-label="Adwright">', 1))
write("icon-mono.svg", svg(64, 64, glyph_group("#0A0A12", "#0A0A12", "m")))
write("icon-mono-white.svg", svg(64, 64, glyph_group("#FFFFFF", "#FFFFFF", "w")))

# ---------- wordmark ----------
SIZE = 100; TR = -0.025
d_word, w_word = text_path("Adwright", 0, 0, SIZE, "SemiBold", TR)
CAP = 72.8  # altura de maiúscula Inter a 100px
def word_svg(fill, with_media=False):
    pad = 4; top = -(CAP+pad+8); H = CAP+pad*2+8+22   # espaço para descendente do g
    return svg(round(w_word)+pad*2, round(H), f'<path fill="{fill}" d="{d_word}"/>', vb=f"{-pad} {top:.1f} {round(w_word)+pad*2} {round(H)}")
def adaptive(body_light, body_dark, w, h, vb):
    css = '<style>.l{display:inline}.d{display:none}@media (prefers-color-scheme:dark){.l{display:none}.d{display:inline}}</style>'
    return svg(w, h, f'<g class="l">{body_light}</g><g class="d">{body_dark}</g>', vb=vb, extra=css)

pad = 4; top = -(CAP+pad+8); H = round(CAP+pad*2+8+22); W = round(w_word)+pad*2; vbw = f"{-pad} {top:.1f} {W} {H}"
write("wordmark.svg", adaptive(f'<path fill="{INK}" d="{d_word}"/>', f'<path fill="#fff" d="{d_word}"/>', W, H, vbw))
write("wordmark-light.svg", word_svg(INK)); write("wordmark-dark.svg", word_svg("#FFFFFF"))

# ---------- lockup horizontal ----------
def lockup_body(text_fill, uid, S=96):
    # símbolo de S px à esquerda; wordmark com altura de x alinhada ao centro do símbolo
    ws = S*0.60/ (CAP/100) / 100 * 100   # tamanho de fonte: maiúscula = 60% do símbolo
    fs = S*0.60/0.728
    d, w = text_path("Adwright", 0, 0, fs, "SemiBold", TR)
    gap = S*0.26
    base = S/2 + (fs*0.728)/2
    d, w = text_path("Adwright", S+gap, base, fs, "SemiBold", TR)
    icon = f'<g transform="scale({S/64})">{icon_inner(uid)}</g>'
    return icon, f'<path fill="{text_fill}" d="{d}"/>', S+gap+w
S = 96
ic, tx, wid = lockup_body(INK, "a", S); _, txd, _ = lockup_body("#FFFFFF", "b", S)
ic2, _, _ = lockup_body(INK, "c", S); ic3, _, _ = lockup_body(INK, "d", S)
LW = math.ceil(wid); LH = S
write("logo-light.svg", svg(LW, LH, ic + tx))
write("logo-dark.svg", svg(LW, LH, ic2 + txd))
css = '<style>.l{display:inline}.d{display:none}@media (prefers-color-scheme:dark){.l{display:none}.d{display:inline}}</style>'
write("logo.svg", svg(LW, LH, f'<g class="l">{ic}{tx}</g><g class="d">{ic2}{txd}</g>', extra=css))

# ---------- cartazes (banner / social) ----------
def poster(w, h, scale, name, layout):
    s = scale
    bg = (f'<defs><radialGradient id="g1" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({w*0.86} {h*0.18}) rotate(90) scale({h*1.1} {w*0.55})">'
          f'<stop stop-color="{BRAND}" stop-opacity=".55"/><stop offset="1" stop-color="{BRAND}" stop-opacity="0"/></radialGradient>'
          f'<radialGradient id="g2" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({w*0.1} {h*1.05}) rotate(90) scale({h*0.7} {w*0.4})">'
          f'<stop stop-color="{ACCENT}" stop-opacity=".16"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>'
          f'<pattern id="dots" width="{24*s}" height="{24*s}" patternUnits="userSpaceOnUse"><circle cx="{12*s}" cy="{12*s}" r="{1*s}" fill="#fff" fill-opacity=".07"/></pattern>'
          f'<linearGradient id="card" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{BRAND_HI}"/><stop offset="1" stop-color="{BRAND_LO}"/></linearGradient>'
          f'<linearGradient id="card2" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#23233a"/><stop offset="1" stop-color="#14141f"/></linearGradient></defs>'
          f'<rect width="{w}" height="{h}" fill="{INK}"/><rect width="{w}" height="{h}" fill="url(#g1)"/><rect width="{w}" height="{h}" fill="url(#g2)"/><rect width="{w}" height="{h}" fill="url(#dots)"/>')
    write(name, svg(w, h, bg + layout))

def frames(cx, cy, s, uid_prefix):
    """três cartões verticais 9:16 (anúncios em vídeo), em leque suave"""
    out = ""
    cards = [(-150, 26, -7, "card2", 0.9), (150, 14, 7, "card2", 0.9), (0, -10, 0, "card", 1.0)]
    cw, ch = 150*s, 266*s
    for dx, dy, rot, fill, sc in cards:
        x, y = cx+dx*s-cw/2, cy+dy*s-ch/2
        out += f'<g transform="rotate({rot} {cx+dx*s} {cy+dy*s})"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="{18*s}" fill="url(#{fill})" stroke="#fff" stroke-opacity=".14" stroke-width="{1.2*s}"/>'
        if fill == "card":
            # play
            px, py = cx+dx*s, cy+dy*s
            out += f'<circle cx="{px}" cy="{py-18*s}" r="{28*s}" fill="#fff" fill-opacity=".16"/><path d="M{px-9*s} {py-34*s}L{px+16*s} {py-18*s}L{px-9*s} {py-2*s}Z" fill="#fff"/>'
            out += f'<rect x="{x+18*s}" y="{y+ch-62*s}" width="{cw-36*s}" height="{7*s}" rx="{3.5*s}" fill="#fff" fill-opacity=".9"/>'
            out += f'<rect x="{x+18*s}" y="{y+ch-46*s}" width="{(cw-36*s)*0.62}" height="{7*s}" rx="{3.5*s}" fill="#fff" fill-opacity=".5"/>'
            out += f'<rect x="{x+18*s}" y="{y+ch-24*s}" width="{(cw-36*s)*0.4}" height="{9*s}" rx="{4.5*s}" fill="{ACCENT}"/>'
        else:
            out += f'<rect x="{x+16*s}" y="{y+ch-50*s}" width="{(cw-32*s)*0.7}" height="{6*s}" rx="{3*s}" fill="#fff" fill-opacity=".28"/>'
            out += f'<rect x="{x+16*s}" y="{y+ch-36*s}" width="{(cw-32*s)*0.45}" height="{6*s}" rx="{3*s}" fill="#fff" fill-opacity=".16"/>'
            out += f'<circle cx="{x+cw-26*s}" cy="{y+26*s}" r="{7*s}" fill="{ACCENT}" fill-opacity=".85"/>' if dx > 0 else f'<path d="M{x+20*s} {y+20*s}h{22*s}v{22*s}h-{22*s}z" fill="#fff" fill-opacity=".10"/>'
        out += '</g>'
    return out

def lockup_white(x, y, S, uid):
    fs = S*0.60/0.728; gap = S*0.26; base = y + S/2 + fs*0.728/2
    d, w = text_path("Adwright", x+S+gap, base, fs, "SemiBold", TR)
    return f'<g transform="translate({x} {y}) scale({S/64})">{icon_inner(uid)}</g><path fill="#fff" d="{d}"/>'

EN = "From one sentence to a finished video ad."; PT = "Adwright, a fábrica de criativos com IA."
# social 1280x640
s = 1.0
d1, w1 = text_path("From one sentence", 0, 0, 68, "SemiBold", -0.03)
lay = lockup_white(88, 92, 76, "p")
y1 = 318
dA, _ = text_path("From one sentence", 88, y1, 66, "SemiBold", -0.03)
dB, _ = text_path("to a finished video ad.", 88, y1+80, 66, "SemiBold", -0.03)
dC, _ = text_path("Adwright, a fábrica de criativos com IA.", 88, y1+80+66, 30, "Regular", -0.005)
lay += f'<path fill="#fff" d="{dA}"/><path fill="#fff" d="{dB}"/><path fill="#B9B9CC" d="{dC}"/>'
lay += frames(1030, 340, 1.08, "s")
poster(1280, 640, 1, "social-preview.svg", lay)

# banner 1600x400
lay = lockup_white(96, 84, 68, "q")
dA, _ = text_path("From one sentence to a finished video ad.", 96, 238, 52, "SemiBold", -0.028)
dC, _ = text_path("a fábrica de criativos com IA — peça em português, receba o vídeo pronto.", 96, 296, 26, "Regular", -0.005)
lay += f'<path fill="#fff" d="{dA}"/><path fill="#B9B9CC" d="{dC}"/>'
lay += frames(1400, 205, 0.86, "b")
poster(1600, 400, 1, "readme-banner.svg", lay)

# ---------- tokens ----------
pairs = [("branco sobre marca", WHITE, BRAND), ("branco sobre marca escura", WHITE, BRAND_LO), ("ink sobre acento", INK, ACCENT),
         ("acento sobre ink", ACCENT, INK), ("branco sobre ink", WHITE, INK), ("neutro 400 sobre ink", NEUTRAL["400"], INK),
         ("neutro 300 sobre ink", NEUTRAL["300"], INK), ("neutro 600 sobre branco", NEUTRAL["600"], WHITE),
         ("neutro 500 sobre branco", NEUTRAL["500"], WHITE), ("ink sobre neutro 50", INK, NEUTRAL["50"]),
         ("marca sobre branco (links)", BRAND, WHITE), ("marca clara sobre ink", BRAND_HI, INK), ("marca sobre ink (so grafico)", BRAND, INK)]
contrast = [{"par": n, "texto": a, "fundo": b, "razao": ratio(a, b), "AA_texto": ratio(a, b) >= 4.5, "AA_grande_ou_grafico": ratio(a, b) >= 3} for n, a, b in pairs]
tokens = {
  "name": "Adwright", "version": "5.0.0",
  "color": {"brand": {"DEFAULT": BRAND, "high": BRAND_HI, "low": BRAND_LO}, "accent": ACCENT, "ink": INK, "neutral": NEUTRAL,
            "semantic": {"success": "#12B76A", "danger": "#E5484D"},
            "bg": {"dark": INK, "light": WHITE}, "text": {"on-dark": WHITE, "on-light": INK, "muted-on-dark": NEUTRAL["300"], "muted-on-light": NEUTRAL["600"]}},
  "typography": {"family": {"sans": "Inter, ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif", "mono": "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"},
                 "weight": {"regular": 400, "medium": 500, "semibold": 600, "bold": 700}, "tracking": {"display": "-0.03em", "heading": "-0.02em", "body": "0"},
                 "scale": {"xs": "12px", "sm": "14px", "base": "16px", "lg": "20px", "xl": "28px", "2xl": "40px", "3xl": "56px"}},
  "radius": {"sm": "6px", "md": "10px", "lg": "16px", "icon": "23.4%"},
  "contrast": contrast, "font": {"name": "Inter", "license": "SIL OFL 1.1", "files": "assets/brand/fonts/"}}
json.dump(tokens, open(os.path.join(OUT, "tokens.json"), "w"), indent=2, ensure_ascii=False); open(os.path.join(OUT, "tokens.json"), "a").write("\n")
css = ["/* Adwright: tokens da marca (gerado por assets/brand/src/build_svgs.py) */", ":root {"]
css += [f"  --ad-brand: {BRAND};", f"  --ad-brand-high: {BRAND_HI};", f"  --ad-brand-low: {BRAND_LO};", f"  --ad-accent: {ACCENT};", f"  --ad-ink: {INK};"]
css += [f"  --ad-neutral-{k}: {v};" for k, v in NEUTRAL.items()]
css += ["  --ad-success: #12B76A;", "  --ad-danger: #E5484D;",
        "  --ad-font-sans: Inter, ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif;",
        "  --ad-font-mono: ui-monospace, 'SF Mono', Menlo, Consolas, monospace;",
        "  --ad-radius-sm: 6px; --ad-radius-md: 10px; --ad-radius-lg: 16px;",
        "  --ad-bg: var(--ad-neutral-0); --ad-fg: var(--ad-ink); --ad-muted: var(--ad-neutral-600);", "}",
        "@media (prefers-color-scheme: dark) { :root { --ad-bg: var(--ad-ink); --ad-fg: var(--ad-neutral-0); --ad-muted: var(--ad-neutral-300); } }"]
open(os.path.join(OUT, "tokens.css"), "w").write("\n".join(css) + "\n")
for c in contrast: print(c["razao"], c["par"])
