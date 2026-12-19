"""Testes SEM internet: o OpenRouter é simulado com httpx.MockTransport.

Não existem na aula. Servem para testar o NOSSO código (o que enviamos e como
tratamos a resposta) sem depender de chave, de rede, nem de qual modelo está no ar.
"""
import json
from dataclasses import replace

import httpx
from fastapi.testclient import TestClient

from config import ProviderSort, config
from openrouter_service import OpenRouterService
from server import create_app


def make_client(fake_openrouter) -> TestClient:
    """Monta o app com um OpenRouter falso. `fake_openrouter(request) -> httpx.Response`."""
    http = httpx.Client(base_url=config.base_url, transport=httpx.MockTransport(fake_openrouter))
    service = OpenRouterService(replace(config, provider_sort=ProviderSort(by="price")), client=http)
    return TestClient(create_app(service))


def test_envia_payload_de_roteamento_e_devolve_modelo_escolhido():
    enviados = []

    def fake_openrouter(request: httpx.Request) -> httpx.Response:
        enviados.append(json.loads(request.content))
        return httpx.Response(200, json={
            "model": "arcee-ai/trinity-large-preview:free",
            "choices": [{"message": {"role": "assistant", "content": "Rate limiting is..."}}],
        })

    response = make_client(fake_openrouter).post("/chat", json={"question": "What is rate limiting?"})

    assert response.status_code == 200
    assert response.json() == {"model": "arcee-ai/trinity-large-preview:free", "content": "Rate limiting is..."}
    body = enviados[0]
    assert body["models"] == list(config.models)
    assert body["provider"] == {"sort": {"by": "price", "partition": "none"}}
    assert body["max_tokens"] == 100
    assert body["messages"][1] == {"role": "user", "content": "What is rate limiting?"}


def test_pergunta_curta_e_rejeitada_antes_de_chamar_o_llm():
    def fake_openrouter(request):
        raise AssertionError("não deveria chamar o OpenRouter")

    response = make_client(fake_openrouter).post("/chat", json={"question": "oi"})
    assert response.status_code == 422  # validação do Pydantic (no Fastify seria 400)


def test_erro_do_openrouter_vira_502():
    def fake_openrouter(request):
        return httpx.Response(429, json={"error": {"message": "Rate limit exceeded"}})

    response = make_client(fake_openrouter).post("/chat", json={"question": "What is rate limiting?"})
    assert response.status_code == 502
    assert "Rate limit" in response.json()["detail"]


def test_resposta_sem_conteudo_vira_texto_vazio():
    def fake_openrouter(request):
        return httpx.Response(200, json={"model": "x", "choices": []})

    response = make_client(fake_openrouter).post("/chat", json={"question": "What is rate limiting?"})
    assert response.json()["content"] == ""  # na aula viraria a string "undefined"
