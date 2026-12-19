"""Equivalente ao router.e2e.test.ts: chama o OpenRouter DE VERDADE.

Atenção: são testes frágeis. Afirmam qual modelo vence, mas preços, velocidades
e a lista de modelos gratuitos mudam com o tempo. Falhar aqui não significa bug.
Rodar só estes:  pytest -m e2e
"""
from dataclasses import replace

import pytest
from fastapi.testclient import TestClient

from config import ProviderSort, config
from openrouter_service import OpenRouterService
from server import create_app

pytestmark = [
    pytest.mark.e2e,
    pytest.mark.skipif(not config.api_key, reason="OPENROUTER_API_KEY não definida"),
]


def ask_with_sort(by: str) -> dict:
    # replace() cria uma cópia com campos trocados: o {...config, provider: {...}} do JS
    custom = replace(config, provider_sort=ProviderSort(by=by))
    client = TestClient(create_app(OpenRouterService(custom)))  # TestClient = app.inject
    response = client.post("/chat", json={"question": "What is rate limiting?"})
    assert response.status_code == 200, response.text
    return response.json()


def test_routes_to_cheapest_model_when_sorting_by_price():
    assert ask_with_sort("price")["model"] == "arcee-ai/trinity-large-preview:free"


def test_routes_to_highest_throughput_model_when_sorting_by_throughput():
    assert ask_with_sort("throughput")["model"] == "nvidia/nemotron-3-nano-30b-a3b:free"
