"""O estado do grafo: o "formulário" que passa de nó em nó.

No JS o professor define o estado com Zod; aqui usamos TypedDict.
"""
from typing import Annotated, Literal, TypedDict

from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages

Command = Literal["uppercase", "lowercase", "unknown"]


class GraphState(TypedDict):
    # Annotated[..., add_messages] é o REDUCER (o MessagesZodMeta do JS):
    # quando um nó devolve {"messages": [nova]}, a nova mensagem é ACRESCENTADA
    # ao histórico, em vez de substituir a lista inteira.
    messages: Annotated[list[AnyMessage], add_messages]
    output: str        # o texto sendo processado
    command: Command   # a intenção identificada
