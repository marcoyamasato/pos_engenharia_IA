"""Último nó: registra a resposta no histórico como mensagem da IA."""
from langchain_core.messages import AIMessage

from graph.state import GraphState


def chat_response_node(state: GraphState) -> dict:
    # Graças ao reducer add_messages, devolver uma lista com UMA mensagem
    # significa "acrescente esta ao histórico", não "troque o histórico por ela".
    return {"messages": [AIMessage(content=state["output"])]}
