from graph.state import GraphState


def upper_case_node(state: GraphState) -> dict:
    return {"output": state["output"].upper()}
