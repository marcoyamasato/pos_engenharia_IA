"""Equivalente ao server.ts: a API HTTP do gateway (Fastify -> FastAPI)."""
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from openrouter_service import LLMResponse, OpenRouterService


class ChatRequest(BaseModel):
    """Validação da entrada (o 'schema' do Fastify). Pergunta faltando ou curta -> erro 422."""
    question: str = Field(min_length=5)


def create_app(router_service: OpenRouterService) -> FastAPI:
    app = FastAPI(title="Smart Model Router Gateway")

    # `def` (síncrono): o FastAPI roda em uma thread separada, então não trava o servidor
    @app.post("/chat", response_model=LLMResponse)
    def chat(request: ChatRequest) -> LLMResponse:
        try:
            return router_service.generate(request.question)
        except httpx.HTTPStatusError as error:
            # Erro vindo do OpenRouter (chave inválida, limite de uso, modelo indisponível...)
            print("Erro do OpenRouter:", error.response.status_code, error.response.text)
            raise HTTPException(status_code=502, detail=error.response.text)
        except httpx.HTTPError as error:
            # Erro de rede (timeout, sem conexão...)
            print("Erro de rede:", error)
            raise HTTPException(status_code=500, detail=str(error))

    return app
