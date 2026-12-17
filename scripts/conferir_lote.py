"""Confere os roteiros de um lote antes de gastar o áudio: textos longos demais e temas repetidos.
Uso: python scripts/conferir_lote.py lote02"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parent.parent / "receitas"
LIM = {"gancho": 51, "passo": 48, "dica": 37, "detalhe": 34, "errado": 32, "certo": 33, "antes": 37, "depois": 32,
       "ingrediente": 19, "qtd": 14, "item": 24, "pergunta": 26}
lote = sys.argv[1]
ler = lambda f: json.loads(f.read_text(encoding="utf-8"))
antigos = {}
for p in RAIZ.glob("lote*"):
    if p.name != lote:
        for f in p.glob("[0-9][0-9]-*.json"):
            antigos[f.stem[3:]] = p.name
problemas = 0
for f in sorted((RAIZ / lote).glob("[0-9][0-9]-*.json")):
    v = ler(f)
    campos = [("gancho", v["gancho"]), ("dica", v.get("dica")), ("antes", v.get("antes")), ("depois", v.get("depois")),
              ("pergunta", v.get("pergunta"))]
    campos += [("passo", p) for p in v.get("passos", [])]
    for i in v.get("ingredientes", []):
        campos += [("ingrediente", i["nome"]), ("qtd", i["qtd"])]
    for i in v.get("itens", []):
        campos += [("item", i["nome"]), ("detalhe", i["detalhe"])]
    for e in v.get("erros", []):
        campos += [("errado", e["errado"]), ("certo", e["certo"])]
    for k, s in campos:
        if s and len(s) > LIM[k]:
            problemas += 1
            print(f"LONGO {f.stem} {k} {len(s)}/{LIM[k]}: {s}")
    if f.stem[3:] in antigos:
        problemas += 1
        print(f"REPETIDO {f.stem} (já existe no {antigos[f.stem[3:]]})")
    print(f"{f.stem:<34} {v['gancho']}  [{len(' '.join(v['narracao']).split())} palavras]")
print("Problemas:", problemas)
