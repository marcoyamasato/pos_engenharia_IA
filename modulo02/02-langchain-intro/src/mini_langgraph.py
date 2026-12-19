"""MATERIAL DE ESTUDO: um "LangGraph" simplificado, em Python puro.

Mostra o que acontece por dentro quando você faz StateGraph(...), add_node,
add_edge, add_conditional_edges, compile() e invoke(). Usa os MESMOS nós da aula.

    python src/mini_langgraph.py

O LangGraph real faz muito mais (nós em paralelo, checkpoints, streaming, retries),
mas o ciclo central é este.
"""
from typing import get_type_hints

START, END = "__start__", "__end__"


class MiniStateGraph:
    def __init__(self, state_schema):
        # 1) Lê o formato do estado e descobre o REDUCER de cada campo.
        #    Annotated[list, add_messages] -> o campo "messages" usa add_messages.
        #    Campos sem Annotated -> o valor novo substitui o antigo.
        hints = get_type_hints(state_schema, include_extras=True)
        self.reducers = {}
        for campo, tipo in hints.items():
            metadata = getattr(tipo, "__metadata__", ())   # o que vem depois da vírgula no Annotated
            self.reducers[campo] = metadata[0] if metadata else None

        self.nodes = {}               # nome -> função
        self.edges = {}               # nome -> próximo nome (arestas fixas)
        self.conditional = {}         # nome -> (função roteadora, mapa)

    # 2) add_node / add_edge / add_conditional_edges só GUARDAM em dicionários.
    #    Nada é executado aqui.
    def add_node(self, name, func):
        self.nodes[name] = func

    def add_edge(self, origem, destino):
        self.edges[origem] = destino

    def add_conditional_edges(self, origem, roteador, mapa):
        self.conditional[origem] = (roteador, mapa)

    # 3) compile(): confere se a estrutura faz sentido e devolve algo executável.
    def compile(self):
        for origem in list(self.edges) + list(self.conditional):
            if origem != START and origem not in self.nodes:
                raise ValueError(f"Aresta saindo de um nó que não existe: {origem}")
        return CompiledMiniGraph(self)


class CompiledMiniGraph:
    def __init__(self, builder):
        self.b = builder

    def _merge(self, state, update):
        """Junta o que o nó devolveu ao estado, campo a campo."""
        novo = dict(state)
        for campo, valor in update.items():
            if campo not in self.b.reducers:
                continue                                    # chave desconhecida: descartada em silêncio
            reducer = self.b.reducers[campo]
            if reducer and campo in novo:
                novo[campo] = reducer(novo[campo], valor)   # ex.: add_messages acrescenta
            else:
                novo[campo] = valor                         # padrão: substitui
        return novo

    def _proximo(self, atual, state):
        """Decide o próximo nó: aresta condicional (chama o roteador) ou fixa."""
        if atual in self.b.conditional:
            roteador, mapa = self.b.conditional[atual]
            return mapa[roteador(state)]
        return self.b.edges[atual]

    def stream(self, input_state):
        # 4) O CICLO CENTRAL: roda um nó, junta a saída ao estado, escolhe o próximo.
        state = self._merge({}, input_state)
        atual = self.b.edges[START]
        while atual != END:
            update = self.b.nodes[atual](state)   # chama a SUA função com o estado completo
            state = self._merge(state, update)    # o retorno volta para o estado aqui
            yield {atual: update}, state           # entrega o passo (é isto que o stream faz)
            atual = self._proximo(atual, state)

    def invoke(self, input_state):
        state = input_state
        for _, state in self.stream(input_state):   # roda tudo e fica só com o último estado
            pass
        return state


if __name__ == "__main__":
    from langchain_core.messages import HumanMessage

    from graph.graph import build_graph, route_by_command
    from graph.nodes.chat_response_node import chat_response_node
    from graph.nodes.fallback_node import fallback_node
    from graph.nodes.identify_intent_node import identify_intent
    from graph.nodes.lower_case_node import lower_case_node
    from graph.nodes.upper_case_node import upper_case_node
    from graph.state import GraphState

    # Mesma montagem do graph.py, só que com a nossa classe
    w = MiniStateGraph(GraphState)
    print("Reducers descobertos:", {c: (r.__name__ if r else "substitui") for c, r in w.reducers.items()})
    w.add_node("identify_intent", identify_intent)
    w.add_node("chat_response", chat_response_node)
    w.add_node("uppercase", upper_case_node)
    w.add_node("lowercase", lower_case_node)
    w.add_node("fallback", fallback_node)
    w.add_edge(START, "identify_intent")
    w.add_conditional_edges("identify_intent", route_by_command,
                            {"uppercase": "uppercase", "lowercase": "lowercase", "fallback": "fallback"})
    for n in ("uppercase", "lowercase", "fallback"):
        w.add_edge(n, "chat_response")
    w.add_edge("chat_response", END)
    mini = w.compile()

    entrada = {"messages": [HumanMessage(content="make this upper")]}
    print("\n--- Passo a passo no mini grafo ---")
    for passo, estado in mini.stream(entrada):
        print(passo)
        print("   estado agora:", {k: (v if k != "messages" else [m.content for m in v]) for k, v in estado.items()})

    real = build_graph().invoke(entrada)
    final = mini.invoke(entrada)
    print("\nMesmo resultado que o LangGraph real?",
          final["output"] == real["output"] and len(final["messages"]) == len(real["messages"]))
