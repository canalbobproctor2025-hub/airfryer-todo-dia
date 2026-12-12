"""Gera a legenda (caption) do Instagram de cada Reel a partir do roteiro.

Uso:  python scripts/legendas.py receitas/lote01        (preenche o campo "legenda" de cada NN-*.json)
      python scripts/legendas.py receitas/lote01 --forcar  (refaz também as que já têm legenda)
"""
import json
import sys
from pathlib import Path

ARROBA = "@airfryertododia_"
BASE = ["#airfryer", "#receitasairfryer", "#airfryertododia", "#fritadeiraeletrica", "#receitasfaceis"]
EXTRAS = {
    "receita": ["#receitarapida", "#comidacaseira", "#receitasdodia", "#cozinhapratica", "#semfritura"],
    "top3": ["#dicasdecozinha", "#receitasrapidas", "#cozinhafacil", "#ideiasdereceitas", "#airfryerbrasil"],
    "antesdepois": ["#antesedepois", "#crocante", "#semoleo", "#receitasaudavel", "#airfryerbrasil"],
    "dica": ["#dicasairfryer", "#dicasdecozinha", "#cozinhainteligente", "#truquesdecozinha", "#airfryerbrasil"],
}
CTA = f"🔖 Salva pra fazer depois e segue {ARROBA} pra ter receita de airfryer todo dia!"


def titulo_frase(s):
    s = s.strip().rstrip("!?.").lower()
    return s[:1].upper() + s[1:]


def legenda(v):
    m = v.get("modelo", "receita")
    linhas = []
    if m == "receita":
        linhas += [f"{v['emoji']} {titulo_frase(v['gancho'])}! Receita completa 👇", "", "🛒 Ingredientes:"]
        linhas += [f"• {i['nome']}: {i['qtd']}" for i in v["ingredientes"]]
        linhas += ["", "👩‍🍳 Modo de preparo:"]
        linhas += [f"{n}. {p}" for n, p in enumerate(v["passos"], 1)]
        linhas += [f"{len(v['passos']) + 1}. Airfryer a {v['temperatura']}°C por {v['minutos']} minutos"]
        if v.get("dica"):
            linhas += ["", f"💡 {v['dica']}"]
    elif m == "top3":
        linhas += [f"{v['emoji']} {titulo_frase(v['gancho'])}!", ""]
        for pos, it in zip([3, 2, 1], v["itens"]):
            linhas += [f"{'👑 ' if pos == 1 else ''}#{pos} {it['emoji']} {it['nome']}: {it['temperatura']}°C por {it['minutos']} min ({it['detalhe']})"]
        linhas += ["", f"💬 {titulo_frase(v['pergunta'])}? Conta aqui nos comentários!"]
    elif m == "antesdepois":
        linhas += [f"{v['emoji']} {titulo_frase(v['gancho'])}!", "",
                   f"⬅️ Antes: {v['antes']}",
                   f"🔥 Airfryer a {v['temperatura']}°C por {v['minutos']} minutos",
                   f"➡️ Depois: {v['depois']}"]
        if v.get("dica"):
            linhas += ["", f"💡 {v['dica']}"]
    elif m == "dica":
        linhas += [f"{v['emoji']} {titulo_frase(v['gancho'])}!", ""]
        for n, e in enumerate(v["erros"], 1):
            linhas += [f"❌ Erro {n}: {e['errado']}", f"✅ Certo: {e['certo']}", ""]
        linhas += ["📲 Manda pra alguém que tem airfryer!"]
    linhas += ["", CTA, "", " ".join(BASE + EXTRAS[m])]
    return "\n".join(linhas)


if __name__ == "__main__":
    pasta = Path(sys.argv[1])
    forcar = "--forcar" in sys.argv
    n = 0
    for arq in sorted(pasta.glob("[0-9][0-9]-*.json")):
        v = json.loads(arq.read_text(encoding="utf-8"))
        if v.get("legenda") and not forcar:
            continue
        v["legenda"] = legenda(v)
        if len(v["legenda"]) > 2200:
            sys.exit(f"{arq.name}: legenda passou de 2200 caracteres")
        arq.write_text(json.dumps(v, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n += 1
    print(f"{n} legendas geradas em {pasta}")
