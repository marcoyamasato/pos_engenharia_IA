from graph.state import GraphState


def lower_case_node(state: GraphState) -> dict:
    return {"output": state["output"].lower()}
