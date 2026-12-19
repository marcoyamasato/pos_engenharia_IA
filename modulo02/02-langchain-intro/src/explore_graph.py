"""NOVO (não existe na aula): para ESTUDAR o grafo sem servidor.

    python src/explore_graph.py

1. Mostra o desenho do grafo (Mermaid: cole em https://mermaid.live para ver).
2. Executa passo a passo, mostrando o que cada nó mudou no estado.
"""
from langchain_core.messages import HumanMessage

from graph.graph import build_graph

graph = build_graph()

print("=== Desenho do grafo (Mermaid) ===")
print(graph.get_graph().draw_mermaid())

for question in ["make THis message UPPER please!", "MAKE THIS LOWER PLEASE!", "HEY THERE!"]:
    print(f"\n=== Pergunta: {question!r} ===")
    # stream_mode="updates": em vez do resultado final, entrega o que CADA nó devolveu
    for step in graph.stream({"messages": [HumanMessage(content=question)]}, stream_mode="updates"):
        for node_name, update in step.items():
            print(f"  [{node_name}] devolveu: {update}")
