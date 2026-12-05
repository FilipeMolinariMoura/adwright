"""Régua de entonação: mede ritmo, pitch, finais de frase, pausas e ênfase de uma narração.

uso: python regua.py <audio.wav> <whisper.json> [--rotulo X] [--saida out.json]
O json é a saída do Whisper com tempo por palavra (segments[].words[]).
"""
import argparse, json, re, subprocess, sys
import numpy as np
import parselmouth

VOG = re.compile(r"[aeiouáéíóúâêôãõày]+", re.I)


def silabas(p):
    p = p.lower()
    n = len(VOG.findall(p))
    return max(1, n)


def ler(audio):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype="<f4").astype(np.float64), 16000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio"); ap.add_argument("wjson")
    ap.add_argument("--rotulo", default=None); ap.add_argument("--saida", default=None)
    ap.add_argument("--piso", type=float, default=55); ap.add_argument("--teto", type=float, default=300)
    a = ap.parse_args()
    x, sr = ler(a.audio)
    snd = parselmouth.Sound(x, sr)
    pitch = snd.to_pitch_ac(time_step=0.01, pitch_floor=a.piso, pitch_ceiling=a.teto, voicing_threshold=0.3)
    f0 = pitch.selected_array["frequency"]; tt = pitch.xs()
    inten = snd.to_intensity(time_step=0.01); it = inten.xs(); iv = inten.values[0]
    # limpeza: descarta saltos de oitava e quadros isolados (> 6 st longe da mediana local de 15 quadros com voz)
    idx = np.where(f0 > 0)[0]
    lf = np.log2(np.where(f0 > 0, f0, 1))
    for j, i in enumerate(idx):
        viz = idx[max(0, j - 7): j + 8]
        if abs(12 * (lf[i] - np.median(lf[viz]))) > 6:
            f0[i] = 0
    v = f0 > 0
    med = float(np.median(f0[v]))
    st = np.full_like(f0, np.nan); st[v] = 12 * np.log2(f0[v] / med)

    d = json.load(open(a.wjson, encoding="utf-8"))
    W = [w for s in d["segments"] for w in s.get("words", [])]
    for w in W:
        w["word"] = w["word"].strip()
    if not W:
        sys.exit(f"sem palavras no json: {a.wjson}")
    t0, t1 = W[0]["start"], W[-1]["end"]
    fala = t1 - t0
    nsil = sum(silabas(re.sub(r"[^\wÀ-ÿ-]", "", w["word"])) for w in W)

    def janela(ini, fim):
        m = (tt >= ini) & (tt <= fim) & v
        return m

    def int_em(ini, fim):
        m = (it >= ini) & (it <= fim)
        return float(np.max(iv[m])) if m.any() else np.nan

    # unidades: termina em palavra com pontuação
    unid, cur = [], []
    for i, w in enumerate(W):
        cur.append(i)
        if re.search(r"[.,?!:;]$", w["word"]) or i == len(W) - 1:
            unid.append(cur); cur = []
    fala_int = np.nanmax(iv)
    res_u = []
    for k, u in enumerate(unid):
        ws = [W[i] for i in u]
        ini, fim = ws[0]["start"], ws[-1]["end"]
        m = janela(ini, fim + 0.05)
        txt = " ".join(w["word"] for w in ws)
        pont = txt[-1] if txt[-1] in ".,?!:;" else ""
        r = {"texto": txt, "pont": pont, "ini": round(ini, 2), "fim": round(fim, 2)}
        if m.sum() >= 5:
            su = st[m]; tu = tt[m]
            r["mediana_st"] = round(float(np.median(su)), 1)
            r["faixa_st"] = round(float(np.percentile(su, 95) - np.percentile(su, 5)), 1)
            # final: últimos 150 ms com voz contra a mediana da unidade
            ult = tu[-1]
            mf = tu >= ult - 0.15
            r["final_vs_mediana_st"] = round(float(np.mean(su[mf]) - np.median(su)), 1)
            # inclinação nos últimos 400 ms com voz
            ml = tu >= ult - 0.40
            r["inclinacao_st_s"] = round(float(np.polyfit(tu[ml], su[ml], 1)[0]), 1) if ml.sum() >= 5 else None
            # contorno da última palavra: pico dentro dela e onde termina (últimos 60 ms com voz)
            lw = ws[-1]
            mw = janela(lw["start"] - 0.02, lw["end"] + 0.06)
            if mw.sum() >= 4:
                sw = st[mw]
                fim_ = float(np.mean(sw[-4:]))
                r["ult_pico_st"] = round(float(np.max(sw)), 1)
                r["ult_fim_st"] = round(fim_, 1)
                r["queda_no_fim_st"] = round(fim_ - float(np.max(sw)), 1)   # 0 = termina no pico (som de pergunta)
                r["fim_vs_mediana_st"] = round(fim_ - float(np.median(su)), 1)
                pos = int(np.argmax(sw)) / max(1, len(sw) - 1)
                r["forma"] = ("sobe" if r["queda_no_fim_st"] > -1 and r["fim_vs_mediana_st"] > 0.5
                              else "sobe-desce" if pos > 0.25 and r["queda_no_fim_st"] <= -2 else "desce" if r["fim_vs_mediana_st"] < -1 else "plano")
            # pico de F0 da unidade em qual palavra
            pk = tu[int(np.argmax(su))]
            r["pico_f0_palavra"] = next((w["word"] for w in ws if w["start"] - 0.03 <= pk <= w["end"] + 0.03), "?")
        # ênfase: palavra com maior (F0 max relativo + intensidade max) por z
        sc = []
        for w in ws:
            mw = janela(w["start"], w["end"])
            fmax = float(np.max(st[mw])) if mw.sum() else np.nan
            sc.append((w["word"], fmax, int_em(w["start"], w["end"]), w["end"] - w["start"]))
        r["palavras"] = [{"p": s[0], "f0max_st": None if np.isnan(s[1]) else round(s[1], 1),
                          "int_db": None if np.isnan(s[2]) else round(s[2], 1), "dur": round(s[3], 2)} for s in sc]
        if len(sc) > 1:
            f = np.array([s[1] if not np.isnan(s[1]) else np.nanmin([q[1] for q in sc]) for s in sc])
            i_ = np.array([s[2] if not np.isnan(s[2]) else np.nanmin([q[2] for q in sc]) for s in sc])
            z = lambda q: (q - q.mean()) / (q.std() + 1e-6)
            r["enfase"] = sc[int(np.argmax(z(f) + z(i_)))][0]
        else:
            r["enfase"] = ws[0]["word"]
        # pausa após a unidade: silêncio real medido pela intensidade entre fim e início da próxima
        if k + 1 < len(unid):
            nxt = W[unid[k + 1][0]]["start"]
            g0, g1 = fim - 0.08, nxt + 0.08
            mm = (it >= g0) & (it <= g1)
            p5_, p95_ = np.percentile(iv, 5), np.percentile(iv, 95)
            limiar = max(fala_int - 28, p5_ + 0.3 * (p95_ - p5_))
            sil = iv[mm] < limiar
            # maior sequência contínua de silêncio
            best = run = 0
            for s_ in sil:
                run = run + 1 if s_ else 0; best = max(best, run)
            r["pausa_whisper_s"] = round(nxt - fim, 2)
            r["pausa_silencio_s"] = round(best * 0.01, 2)
        res_u.append(r)

    tot = {
        "rotulo": a.rotulo or a.audio, "dur_fala_s": round(fala, 2), "palavras": len(W),
        "ppm": round(len(W) / fala * 60, 0), "silabas_s": round(nsil / fala, 2),
        "f0_mediana_hz": round(med, 1),
        "faixa_p5_p95_st": round(float(np.nanpercentile(st, 95) - np.nanpercentile(st, 5)), 1),
        "desvio_st": round(float(np.nanstd(st)), 2),
    }
    afirm = [r for r in res_u if r["pont"] in ".!" and "final_vs_mediana_st" in r]
    virg = [r for r in res_u if r["pont"] == "," and "final_vs_mediana_st" in r]
    if afirm:
        af = [r for r in afirm if "forma" in r]
        tot["afirm_fim_vs_mediana_st"] = round(float(np.mean([r["fim_vs_mediana_st"] for r in af])), 1)
        tot["afirm_queda_no_fim_st"] = round(float(np.mean([r["queda_no_fim_st"] for r in af])), 1)
        tot["afirm_formas"] = {k: sum(r["forma"] == k for r in af) for k in ("desce", "sobe-desce", "plano", "sobe")}
        tot["afirm_termina_baixo_pct"] = round(100 * np.mean([r["fim_vs_mediana_st"] < -1 for r in af]), 0)
    if virg:
        tot["virgula_final_medio_st"] = round(float(np.mean([r["final_vs_mediana_st"] for r in virg])), 1)
    pf = [r["pausa_silencio_s"] for r in res_u if r["pont"] in ".!?" and "pausa_silencio_s" in r]
    pv = [r["pausa_silencio_s"] for r in res_u if r["pont"] == "," and "pausa_silencio_s" in r]
    if pf: tot["pausa_frase_mediana_s"] = round(float(np.median(pf)), 2); tot["pausa_frase_faixa"] = [min(pf), max(pf)]
    if pv: tot["pausa_virgula_mediana_s"] = round(float(np.median(pv)), 2); tot["pausa_virgula_faixa"] = [min(pv), max(pv)]
    # cauda: energia nos 150 ms após a última palavra
    tail = x[int((t1 + 0.05) * sr): int((t1 + 0.25) * sr)]
    tot["cauda_rms"] = round(float(np.sqrt(np.mean(tail ** 2))) if len(tail) else 0.0, 4)
    out = {"total": tot, "unidades": res_u}
    if a.saida:
        json.dump(out, open(a.saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(tot, ensure_ascii=False))
    for r in res_u:
        print(f'  [{r["ini"]:5.2f}-{r["fim"]:5.2f}] {r["texto"][:50]:50s} {r.get("forma","?"):10s} fim/med {r.get("fim_vs_mediana_st")!s:>5} '
              f'queda {r.get("queda_no_fim_st")!s:>5} faixa {r.get("faixa_st")!s:>4} enf={r["enfase"]:<12} '
              f'pico={r.get("pico_f0_palavra","?"):<12} pausa {r.get("pausa_silencio_s","-")}/{r.get("pausa_whisper_s","-")}')


if __name__ == "__main__":
    main()
