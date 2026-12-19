# 01 — Smart Model Router Gateway (versão Python)

Original (JS): `modulo02-integracao-apis-llms/01-smart-model-router-gateway`

Um **gateway**: uma API `POST /chat` que repassa a pergunta ao OpenRouter com uma
**lista de modelos** e um **critério** (`price`, `throughput` ou `latency`).
Quem escolhe o modelo é o OpenRouter; a resposta diz qual foi escolhido.

| JS (aula) | Python (aqui) |
|---|---|
| `src/config.ts` | `src/config.py` |
| `src/openrouterService.ts` (SDK `@openrouter/sdk`) | `src/openrouter_service.py` (**httpx**, requisição explícita) |
| `src/server.ts` (Fastify) | `src/server.py` (FastAPI + Pydantic) |
| `src/index.ts` | `src/main.py` (uvicorn) |
| `tests/router.e2e.test.ts` (`node:test` + `app.inject`) | `tests/test_router_e2e.py` (pytest + `TestClient`) |
| — | `tests/test_router_unit.py` (**novo**: testes sem internet, com `httpx.MockTransport`) |

## Rodando (Windows / PowerShell)
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    copy .env.example .env          # e preencha OPENROUTER_API_KEY
    python src/main.py              # abra http://localhost:3000/docs

## Testes
    pytest                  # todos (os e2e são pulados se não houver chave)
    pytest -m "not e2e"     # só os sem internet
    pytest -m e2e           # só os que chamam o OpenRouter de verdade

## Diferenças em relação à aula
1. Sem SDK: a requisição HTTP é montada à mão (`build_payload`), para ver o JSON real.
2. Resposta vazia vira `""` (na aula virava o texto `"undefined"`).
3. Erros do OpenRouter viram `502` com a mensagem; erros de rede, `500` (na aula, `500` sem corpo).
4. A chave vem do config injetado (`self.config`), não do global.
5. Pergunta inválida devolve `422` (padrão do FastAPI) em vez de `400` (padrão do Fastify).
