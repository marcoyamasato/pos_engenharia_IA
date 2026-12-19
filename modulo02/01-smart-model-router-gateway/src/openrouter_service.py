"""Equivalente ao openrouterService.ts, mas falando HTTP 'na mão' com httpx.

O SDK do professor (@openrouter/sdk) esconde a requisição. Aqui ela fica explícita:
você vê exatamente o JSON que sai e o JSON que volta.
"""
import httpx
from pydantic import BaseModel

from config import ModelConfig, config as default_config


class LLMResponse(BaseModel):
    """O que o gateway devolve: qual modelo respondeu e o texto."""
    model: str
    content: str


class OpenRouterService:
    def __init__(self, config: ModelConfig | None = None, client: httpx.Client | None = None):
        self.config = config or default_config  # o "configOverride ?? config" do TS
        # O client pode ser injetado (os testes passam um client falso, sem internet).
        # Diferença da aula: aqui usamos self.config (o override) também para a chave.
        self.client = client or httpx.Client(
            base_url=self.config.base_url,
            headers={
                "Authorization": f"Bearer {self.config.api_key}",
                "HTTP-Referer": self.config.http_referer,
                "X-Title": self.config.x_title,
            },
            timeout=60.0,  # LLM pode demorar; o padrão do httpx (5s) é curto demais
        )

    def build_payload(self, prompt: str) -> dict:
        """Monta o corpo da requisição. Separado para você poder imprimir e estudar."""
        c = self.config
        return {
            "models": list(c.models),  # lista de candidatos (não um "model" só)
            "messages": [
                {"role": "system", "content": c.system_prompt},
                {"role": "user", "content": prompt},
            ],
            "stream": False,
            "temperature": c.temperature,
            "max_tokens": c.max_tokens,  # na API HTTP é snake_case; o SDK JS usa maxTokens
            "provider": {
                "sort": {"by": c.provider_sort.by, "partition": c.provider_sort.partition},
            },
        }

    def generate(self, prompt: str) -> LLMResponse:
        response = self.client.post("/chat/completions", json=self.build_payload(prompt))
        response.raise_for_status()  # 4xx/5xx viram exceção (httpx.HTTPStatusError)
        data = response.json()

        # Formato da resposta (padrão OpenAI):
        # {"model": "...", "choices": [{"message": {"role": "assistant", "content": "..."}}], ...}
        choices = data.get("choices") or []
        # Diferença da aula: lá, sem resposta, o texto virava a string "undefined"
        content = (choices[0].get("message", {}).get("content") if choices else None) or ""
        return LLMResponse(model=data["model"], content=content)
