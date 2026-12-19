"""Nó 1: descobre o que o usuário quer.

Na aula é por palavra-chave. Numa aplicação real, este é o nó que vira um LLM
classificando a intenção. O resto do grafo não precisaria mudar.
"""
from graph.state import Command, GraphState


def identify_intent(state: GraphState) -> dict:
    last_message = state["messages"][-1]          # a última mensagem (do usuário)
    text = last_message.content                    # .text no JS
    lower = text.lower()

    command: Command = "unknown"
    if "upper" in lower:                           # includes('upper') no JS
        command = "uppercase"
    elif "lower" in lower:
        command = "lowercase"

    # Diferença da aula: o nó devolve SÓ os campos que mudou (forma idiomática
    # no LangGraph). O próprio LangGraph junta isso ao estado. No JS o professor
    # devolve o estado inteiro com {...state, ...}; os dois funcionam.
    return {"command": command, "output": text}
