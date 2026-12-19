"""Equivalente ao server.ts: API HTTP que executa o grafo."""
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import PlainTextResponse
from langchain_core.messages import HumanMessage
from pydantic import BaseModel, Field

from graph.graph import build_graph

load_dotenv()  # só para o LangSmith (opcional): LANGSMITH_API_KEY, LANGSMITH_TRACING...

graph = build_graph()  # montado uma vez, reaproveitado em todas as requisições


class ChatRequest(BaseModel):
    question: str = Field(min_length=5)


def create_app() -> FastAPI:
    app = FastAPI(title="LangGraph intro")

    # PlainTextResponse: a aula devolve só o texto (reply.send(response.output))
    @app.post("/chat", response_class=PlainTextResponse)
    def chat(request: ChatRequest) -> str:
        try:
            result = graph.invoke({"messages": [HumanMessage(content=request.question)]})
            return result["output"]
        except Exception as error:
            print("Error handling /chat request:", error)
            raise HTTPException(status_code=500, detail="Erro ao processar a mensagem")

    return app
