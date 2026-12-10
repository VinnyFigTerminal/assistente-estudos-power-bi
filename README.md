# Assistente de Estudos em Power BI

Protótipo de assistente para iniciantes que estudam Power BI. Ele identifica a dúvida, consulta uma pequena base de conhecimento e sugere um próximo passo. Quando não encontra informação suficiente, informa a limitação em vez de inventar.

## Os seis passos

1. **Documentação:** público, objetivo e limites estão neste README.
2. **Base de conhecimento:** `data/conhecimento.json` guarda temas, respostas curtas e próximos passos.
3. **Prompts:** `docs/prompt.md` define o comportamento para uma futura integração com IA.
4. **Aplicação funcional:** `src/app.py` oferece conversa no terminal com busca local, sem chave de API.
5. **Avaliação:** `src/avaliar.py` executa casos conhecidos, desconhecidos e ambíguos; métricas em `docs/avaliacao.md`.
6. **Pitch:** `docs/pitch.md` resume problema, solução e valor.

## Como usar

Requer Python 3.10+. Na raiz do projeto:

```bash
python src/app.py
python src/avaliar.py
```

Digite uma pergunta como “O que é Power Query?” ou “Quando uso DAX?”. Digite `sair` para encerrar.

## Como funciona

O aplicativo normaliza acentos e pontuação, compara palavras da pergunta com termos da base e seleciona o tema mais relevante. Um empate ou ausência de correspondência produz uma resposta de incerteza. A base é pequena e as respostas são estáticas; não há modelo generativo conectado nesta versão.

## Limites e evolução

O assistente não acessa relatórios, não calcula métricas e não substitui a documentação oficial. Como melhoria, pode-se acrescentar busca semântica e uma interface web, preservando a regra de citar a fonte e admitir incerteza.

## Fontes para ampliar a base

- [Documentação do Power BI](https://learn.microsoft.com/power-bi/)
- [Documentação do Power Query](https://learn.microsoft.com/power-query/)
- [Visão geral do DAX](https://learn.microsoft.com/dax/dax-overview)
