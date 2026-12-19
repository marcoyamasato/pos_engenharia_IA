"""Equivalente ao router.e2e.test.ts. Não precisa de internet nem de chave:
o grafo desta aula não chama nenhum LLM.
"""
from fastapi.testclient import TestClient
from langchain_core.messages import AIMessage, HumanMessage

from graph.graph import build_graph
from graph.nodes.fallback_node import FALLBACK_MESSAGE
from server import create_app

client = TestClient(create_app())


def ask(question: str):
    return client.post("/chat", json={"question": question})


# ----- Os 3 testes da aula (pela API HTTP) -----

def test_command_upper_transforms_message_into_uppercase():
    msg = "make THis message UPPER please!"
    response = ask(msg)
    assert response.status_code == 200
    assert response.text == msg.upper()


def test_command_lower_transforms_message_into_lowercase():
    msg = "MAKE THIS MESSAGE LOWER PLEASE!"
    response = ask(msg)
    assert response.status_code == 200
    assert response.text == msg.lower()


def test_unknown_command_returns_fallback_message():
    response = ask("HEY THERE!")
    assert response.status_code == 200
    assert response.text == FALLBACK_MESSAGE


# ----- Extras: testando o GRAFO direto, sem servidor -----

def test_grafo_acrescenta_resposta_ao_historico():
    """Mostra o reducer add_messages: a resposta é ACRESCENTADA, não substitui."""
    result = build_graph().invoke({"messages": [HumanMessage(content="make it upper")]})
    messages = result["messages"]
    assert len(messages) == 2
    assert isinstance(messages[0], HumanMessage)
    assert isinstance(messages[1], AIMessage)
    assert messages[1].content == "MAKE IT UPPER"
    assert result["command"] == "uppercase"


def test_pergunta_curta_e_rejeitada():
    assert ask("oi").status_code == 422
