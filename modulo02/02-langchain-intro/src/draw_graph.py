"""Gera a IMAGEM do grafo: grafo.png (e grafo.mmd, o texto Mermaid).

    python src/draw_graph.py

Desenha o grafo que está no código AGORA: se você adicionar nós ou arestas,
rode de novo e a imagem muda.
"""
from pathlib import Path

from graph.graph import build_graph

drawable = build_graph().get_graph()

# 1) O texto Mermaid (sempre funciona, não precisa de internet)
Path("grafo.mmd").write_text(drawable.draw_mermaid(), encoding="utf-8")
print("✅ Texto Mermaid salvo em grafo.mmd")

# 2) A imagem PNG. Usa o site mermaid.ink para desenhar, então precisa de internet.
try:
    Path("grafo.png").write_bytes(drawable.draw_mermaid_png())
    print("✅ Imagem salva em grafo.png (abra o arquivo para ver)")
except Exception as error:
    print("⚠️  Não consegui gerar o PNG:", type(error).__name__, "-", str(error)[:150])
    print("   Alternativa: abra https://mermaid.live e cole o conteúdo de grafo.mmd")
