from graph.state import GraphState

FALLBACK_MESSAGE = "Unknown command. Try 'make this uppercase' or 'convert to lowercase'"


def fallback_node(state: GraphState) -> dict:
    # No JS: new AIMessage(message).content.toString(), uma volta desnecessária
    # que resulta no mesmo texto. Aqui usamos o texto direto.
    return {"output": FALLBACK_MESSAGE}
