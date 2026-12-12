"""Lote de Reels com UM único áudio do Dark Planner (gasta 1 da cota para o lote inteiro).

Etapas (rodar em ordem):
  python scripts/lote.py montar lote01   # receitas/lote01/_fonte/*.json -> receitas/lote01/NN-nome.json + lote/lote01/texto.txt
  python scripts/lote.py gerar  lote01   # 1 chamada ao Dark Planner -> lote/lote01/lote.mp3 (+ SRT)
  python scripts/lote.py cortar lote01   # corta 1 mp3 por Reel e sincroniza as cenas (valida tudo antes)
  python scripts/lote.py render lote01   # renderiza os Reels que ainda não existem em out/lote01/

Como o corte não erra:
  - Entre um Reel e outro há uma pausa de 3s; entre cenas, 0,35s.
  - Pelo SRT, contando palavras, sabemos onde cada Reel deveria começar.
  - O corte só é feito se nesse ponto existir mesmo um silêncio longo (ffmpeg silencedetect).
  - Se qualquer conferência falhar, nada é cortado nem renderizado.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from narrar import ANTECIPA, DARKPLANNER, FIM_EXTRA, FPS, MINIMO, PAUSA, VOZ, cenas_esperadas, ler_trechos  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
PAUSA_REEL = ' <break time="3s"/> '
SILENCIO_MIN = 1.6  # s: só silêncios maiores que isso contam como fronteira de Reel
TOLERANCIA = 1.6  # s: distância máxima entre o início previsto (SRT) e o fim do silêncio
ORDEM_MODELOS = ["receita", "top3", "antesdepois", "dica"]
TRILHAS = ["musica/trilha-01.mp3", "musica/trilha-02.mp3", "musica/trilha-03.mp3", "musica/trilha-04.mp3"]


def pastas(lote):
    return RAIZ / "receitas" / lote, RAIZ / "lote" / lote


def carregar_manifesto(lote):
    _, trab = pastas(lote)
    return json.loads((trab / "manifesto.json").read_text(encoding="utf-8"))


def palavras(texto):
    return texto.split()


# ------------------------------------------------------------------ montar
def montar(lote):
    dest, trab = pastas(lote)
    if (trab / "lote.mp3").exists():
        sys.exit("O áudio do lote já foi gerado: não remonte (a ordem mudaria). Use outro nome de lote.")
    fontes = sorted((dest / "_fonte").glob("*.json"))
    por_modelo = {}
    for f in fontes:
        d = json.loads(f.read_text(encoding="utf-8"))
        por_modelo.setdefault(d["modelo"], []).extend(d["videos"])

    # intercala os modelos para o feed variar (cada modelo espalhado por igual)
    fila = []
    for m, vids in por_modelo.items():
        for i, v in enumerate(vids):
            fila.append(((i + 0.5) / len(vids), ORDEM_MODELOS.index(m), m, v))
    fila.sort(key=lambda x: (x[0], x[1]))

    erros, manifesto, textos, nomes = [], [], [], set()
    for f in dest.glob("[0-9][0-9]-*.json"):
        f.unlink()
    for n, (_, _, modelo, v) in enumerate(fila, start=1):
        v = {"modelo": modelo, **v}
        nome = f"{n:02d}-{v.pop('nome')}"
        if nome in nomes:
            erros.append(f"nome repetido: {nome}")
        nomes.add(nome)
        qtd, ordem = cenas_esperadas(v)
        if len(v["narracao"]) != qtd:
            erros.append(f"{nome}: narracao tem {len(v['narracao'])} frases, precisa de {qtd} ({ordem})")
        for fr in v["narracao"]:
            if re.search(r"\d", fr):
                erros.append(f"{nome}: número com algarismo na narração (escreva por extenso): {fr!r}")
            if "<" in fr or "[" in fr:
                erros.append(f"{nome}: a narração não pode ter tags/pausas: {fr!r}")
        v.setdefault("musica", TRILHAS[(n - 1) % len(TRILHAS)])
        v["lote"] = lote
        (dest / f"{nome}.json").write_text(json.dumps(v, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        manifesto.append({"nome": nome, "modelo": modelo, "palavras": [len(palavras(fr)) for fr in v["narracao"]]})
        textos.append(PAUSA.join(v["narracao"]))
    if erros:
        sys.exit("Corrija antes de gerar:\n- " + "\n- ".join(erros))

    trab.mkdir(parents=True, exist_ok=True)
    texto = PAUSA_REEL.join(textos)
    (trab / "texto.txt").write_text(texto, encoding="utf-8")
    (trab / "manifesto.json").write_text(json.dumps(manifesto, ensure_ascii=False, indent=1), encoding="utf-8")
    contagem = {m: sum(1 for x in manifesto if x["modelo"] == m) for m in ORDEM_MODELOS}
    print(f"{len(manifesto)} Reels | {contagem} | {len(texto)} caracteres (limite 150000)")


# ------------------------------------------------------------------ gerar
def gerar(lote):
    _, trab = pastas(lote)
    mp3 = trab / "lote.mp3"
    if mp3.exists():
        print("Áudio do lote já existe, não vou gastar outro.")
        return
    subprocess.run([sys.executable, DARKPLANNER, "gerar", str(trab / "texto.txt"), str(mp3), VOZ, "--srt"], check=True)


# ------------------------------------------------------------------ cortar
def silencios(mp3):
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(mp3), "-af", f"silencedetect=noise=-40dB:d={SILENCIO_MIN}", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(ini, fim))


def duracao(arq):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(arq)],
                                capture_output=True, text=True, check=True).stdout.strip())


def cortar(lote):
    dest, trab = pastas(lote)
    mp3 = trab / "lote.mp3"
    manifesto = carregar_manifesto(lote)
    trechos = ler_trechos(mp3.with_suffix(".srt"))

    # tempo de início/fim de cada palavra do SRT (interpolado dentro do trecho)
    ini_p, fim_p, txt_p = [], [], []
    for a, b, texto in trechos:
        ws = texto.split()
        for i, w in enumerate(ws):
            ini_p.append(a + (b - a) * i / len(ws))
            fim_p.append(a + (b - a) * (i + 1) / len(ws))
            txt_p.append(w)

    esperadas = []
    for item in manifesto:
        for fr in json.loads((dest / f"{item['nome']}.json").read_text(encoding="utf-8"))["narracao"]:
            esperadas += palavras(fr)
    if len(esperadas) != len(txt_p):
        norm = lambda w: re.sub(r"[^\wà-ú]", "", w.lower())
        k = next((i for i, (a, b) in enumerate(zip(esperadas, txt_p)) if norm(a) != norm(b)), min(len(esperadas), len(txt_p)))
        sys.exit(f"SRT tem {len(txt_p)} palavras, roteiro tem {len(esperadas)}. 1ª diferença na palavra {k}: "
                 f"roteiro {esperadas[k:k+6]} | srt {txt_p[k:k+6]}")

    sils = silencios(mp3)
    total_audio = duracao(mp3)
    print(f"Áudio do lote: {total_audio / 60:.1f} min | silêncios longos: {len(sils)} | Reels: {len(manifesto)}")

    # 1ª palavra de cada Reel e corte no silêncio correspondente
    primeira, g = [], 0
    for item in manifesto:
        primeira.append(g)
        g += sum(item["palavras"])
    cortes_ini, cortes_fim, problemas = [0.0], [], []
    for k in range(1, len(manifesto)):
        t_prev = ini_p[primeira[k]]
        cands = [(abs(e - t_prev), s, e) for s, e in sils if abs(e - t_prev) <= TOLERANCIA]
        if not cands:
            problemas.append(f"{manifesto[k]['nome']}: nenhum silêncio longo perto de {t_prev:.2f}s")
            continue
        _, s, e = min(cands)
        cortes_fim.append(min(s + 0.3, e))
        cortes_ini.append(max(s, e - 0.12))
    cortes_fim.append(total_audio)
    if problemas or len(cortes_ini) != len(manifesto):
        sys.exit("Corte cancelado, nada foi alterado:\n- " + "\n- ".join(problemas))
    usados = len(set(round(c, 2) for c in cortes_ini[1:]))
    if usados != len(manifesto) - 1:
        sys.exit("Corte cancelado: dois Reels caíram no mesmo silêncio.")

    (RAIZ / "public" / "audio" / lote).mkdir(parents=True, exist_ok=True)
    linhas = []
    for k, item in enumerate(manifesto):
        a, b = cortes_ini[k], cortes_fim[k]
        rel = f"audio/{lote}/{item['nome']}.mp3"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", str(mp3),
                        "-c:a", "libmp3lame", "-q:a", "2", str(RAIZ / "public" / rel)], check=True)
        # início de cada cena dentro do Reel
        inicios, acc = [0.0], primeira[k]
        for qtd in item["palavras"][:-1]:
            acc += qtd
            inicios.append(max(0.0, ini_p[acc] - a - ANTECIPA))
        ultima = primeira[k] + sum(item["palavras"]) - 1
        fim = fim_p[ultima] - a + FIM_EXTRA
        marcos = [round(t * FPS) for t in inicios] + [round(fim * FPS)]
        dur = [max(MINIMO, marcos[i + 1] - marcos[i]) for i in range(len(inicios))]

        arq = dest / f"{item['nome']}.json"
        v = json.loads(arq.read_text(encoding="utf-8"))
        v["audio"], v["duracoes"] = rel, dur
        arq.write_text(json.dumps(v, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        linhas.append(f"{item['nome']:<34} áudio {b - a:5.1f}s  vídeo {sum(dur) / FPS:5.1f}s  cenas {len(dur)}")
    (trab / "cortes.json").write_text(json.dumps(
        [{"nome": it["nome"], "inicio": round(cortes_ini[k], 3), "fim": round(cortes_fim[k], 3)} for k, it in enumerate(manifesto)],
        ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(linhas))
    print(f"OK: {len(manifesto)} Reels cortados e sincronizados.")


# ------------------------------------------------------------------ render
def render(lote):
    dest, _ = pastas(lote)
    saida = RAIZ / "out" / lote
    saida.mkdir(parents=True, exist_ok=True)
    for arq in sorted(dest.glob("[0-9][0-9]-*.json")):
        mp4 = saida / f"{arq.stem}.mp4"
        if mp4.exists() and "--forcar" not in sys.argv:
            continue
        subprocess.run([sys.executable, str(RAIZ / "scripts" / "render.py"), str(arq), str(mp4)], check=True)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    {"montar": montar, "gerar": gerar, "cortar": cortar, "render": render}[sys.argv[1]](sys.argv[2])
