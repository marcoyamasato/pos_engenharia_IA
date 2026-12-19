# 02 — LangGraph intro (versão Python)

Original (JS): `modulo02-integracao-apis-llms/02-langchain-intro`

Um grafo com **roteamento por intenção**: identifica o comando na mensagem e
segue um caminho diferente. Ainda **sem LLM** (a intenção é achada por palavra-chave),
para focar nos conceitos: **estado, nós, arestas, arestas condicionais, reducer**.

    START → identify_intent ─┬─► uppercase ─┐
                             ├─► lowercase ─┼─► chat_response → END
                             └─► fallback  ─┘

| JS (aula) | Python (aqui) |
|---|---|
| `graph.ts` (estado com Zod) | `graph/state.py` (TypedDict) + `graph/graph.py` |
| `nodes/*.ts` | `graph/nodes/*.py` |
| `factory.ts` + `langgraph.json` | variável `graph` em `graph.py` + `langgraph.json` |
| `server.ts` (Fastify) | `server.py` (FastAPI) |
| `tests/router.e2e.test.ts` | `tests/test_router.py` |
| — | `explore_graph.py` (**novo**: desenha o grafo e mostra cada passo) |

## Rodando (Windows / PowerShell)
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt

    python src/explore_graph.py     # comece por aqui: desenho + passo a passo
    pytest                          # testes (não precisam de internet nem de chave)
    python src/main.py              # servidor: http://localhost:3000/docs

## Opcional: LangGraph Studio
    pip install "langgraph-cli[inmem]==0.5.2"
    langgraph dev                   # abre o Studio no navegador com o grafo desenhado

Para registrar as execuções no LangSmith, copie `.env.example` para `.env` e
preencha `LANGSMITH_API_KEY`. Sem isso, tudo funciona do mesmo jeito.

## Diferenças em relação à aula
1. Os nós devolvem **só os campos que mudaram** (`{"output": ...}`), a forma idiomática
   no LangGraph. Na aula devolvem o estado inteiro (`{...state, ...}`); os dois funcionam.
2. O `fallback` usa o texto direto (na aula: `new AIMessage(msg).content.toString()`, mesmo resultado).
3. Erro no servidor devolve `500` com mensagem genérica (na aula, `500` sem corpo).
4. Pergunta curta devolve `422` (FastAPI) em vez de `400` (Fastify).
