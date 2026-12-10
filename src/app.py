"""Assistente local de estudos com respostas apoiadas em uma base JSON."""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DADOS = json.loads((BASE / "data" / "conhecimento.json").read_text(encoding="utf-8"))


def normalizar(texto: str) -> str:
    texto = "".join(c for c in unicodedata.normalize("NFKD", texto.lower()) if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", texto).strip()


def responder(pergunta: str) -> str:
    consulta = f" {normalizar(pergunta)} "
    pontuacoes = []
    for item in DADOS:
        pontos = sum(len(normalizar(termo).split()) for termo in item["termos"]
                     if f" {normalizar(termo)} " in consulta)
        pontuacoes.append((pontos, item))
    melhor = max((p for p, _ in pontuacoes), default=0)
    candidatos = [item for pontos, item in pontuacoes if pontos == melhor and pontos > 0]
    if len(candidatos) != 1:
        return "Não tenho informação suficiente para responder com segurança. Tente citar um tema: Power Query, modelagem, DAX ou visualização."
    item = candidatos[0]
    return f"{item['resposta']}\nPróximo passo: {item['proximo_passo']}\nFonte: {item['fonte']}"


if __name__ == "__main__":
    print("Assistente de estudos em Power BI. Digite 'sair' para encerrar.")
    while True:
        try:
            pergunta = input("Você: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if normalizar(pergunta) == "sair":
            break
        print("Assistente:", responder(pergunta))
