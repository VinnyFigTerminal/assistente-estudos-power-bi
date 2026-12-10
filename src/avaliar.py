"""Avaliação simples de cobertura, acerto de tema e incerteza."""
from app import responder

CASOS = [
    ("O que é Power Query?", "power-query"),
    ("Como funciona DAX?", "dax"),
    ("O que é modelagem?", "modelagem"),
    ("Qual gráfico usar?", "visualizacao"),
    ("Como criar um satélite?", None),
    ("DAX e modelagem são iguais?", None),
]


def avaliar():
    acertos = 0
    for pergunta, esperado in CASOS:
        resposta = responder(pergunta)
        if esperado is None:
            ok = "Não tenho informação suficiente" in resposta
        else:
            ok = "Fonte:" in resposta and esperado in {
                "power-query": "power-query" if "Editor do Power Query" in resposta else "",
                "dax": "dax" if "medida simples" in resposta else "",
                "modelagem": "modelagem" if "tabela fato" in resposta else "",
                "visualizacao": "visualizacao" if "pergunta de negócio" in resposta else "",
            }.values()
        acertos += ok
        print(("OK" if ok else "FALHOU"), "-", pergunta)
    print(f"Acertos: {acertos}/{len(CASOS)}")
    return acertos == len(CASOS)


if __name__ == "__main__":
    raise SystemExit(0 if avaliar() else 1)
