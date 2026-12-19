"""Monta o grafo (equivalente ao graph.ts).

    START → identify_intent ─┬─► uppercase ─┐
                             ├─► lowercase ─┼─► chat_response → END
                             └─► fallback  ─┘
"""
from langgraph.graph import END, START, StateGraph

from graph.nodes.chat_response_node import chat_response_node
from graph.nodes.fallback_node import fallback_node
from graph.nodes.identify_intent_node import identify_intent
from graph.nodes.lower_case_node import lower_case_node
from graph.nodes.upper_case_node import upper_case_node
from graph.state import GraphState


def route_by_command(state: GraphState) -> str:
    """Função roteadora da aresta condicional: lê o estado e escolhe o próximo nó."""
    match state["command"]:          # o switch do JS (Python 3.10+)
        case "uppercase":
            return "uppercase"
        case "lowercase":
            return "lowercase"
        case _:
            return "fallback"


def build_graph():
    workflow = StateGraph(GraphState)

    # 1) Nós: nome → função
    workflow.add_node("identify_intent", identify_intent)
    workflow.add_node("chat_response", chat_response_node)
    workflow.add_node("uppercase", upper_case_node)
    workflow.add_node("lowercase", lower_case_node)
    workflow.add_node("fallback", fallback_node)

    # 2) Arestas
    workflow.add_edge(START, "identify_intent")
    workflow.add_conditional_edges(
        "identify_intent",
        route_by_command,
        # mapa "valor devolvido pela roteadora" → "nó de destino"
        {"uppercase": "uppercase", "lowercase": "lowercase", "fallback": "fallback"},
    )
    workflow.add_edge("uppercase", "chat_response")
    workflow.add_edge("lowercase", "chat_response")
    workflow.add_edge("fallback", "chat_response")
    workflow.add_edge("chat_response", END)

    # 3) compile(): valida a estrutura e devolve um grafo executável (.invoke)
    return workflow.compile()


# Usado pelo `langgraph dev` (langgraph.json). Equivale ao factory.ts da aula.
graph = build_graph()
