"""Equivalente ao config.ts: tudo o que define COMO o gateway escolhe o modelo."""
import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class ProviderSort:
    # Critério de roteamento:
    #   "price"      -> menor custo por token
    #   "throughput" -> mais tokens por segundo (vazão)
    #   "latency"    -> menor tempo até o primeiro token
    by: str = "throughput"
    # "none": ignora a ordem da lista `models` e compara todos os modelos
    # pelo critério acima (interpretação do exemplo; confira na aula).
    partition: str = "none"


@dataclass(frozen=True)
class ModelConfig:
    api_key: str = os.getenv("OPENROUTER_API_KEY", "")
    base_url: str = "https://openrouter.ai/api/v1"
    # Cabeçalhos opcionais que identificam o seu app no OpenRouter
    http_referer: str = "http://pos-ia.com"
    x_title: str = "SmartModelRouterGateway"
    port: int = 3000
    # Os mesmos modelos da aula. Modelos ":free" mudam com frequência:
    # se pararem de funcionar, troque por outros gratuitos em openrouter.ai/models
    models: tuple[str, ...] = (
        "arcee-ai/trinity-large-preview:free",   # aula: bem colocado no ranking por preço
        "nvidia/nemotron-3-nano-30b-a3b:free",   # aula: bem colocado no ranking por throughput
    )
    temperature: float = 0.2
    max_tokens: int = 100                        # limita o tamanho (e o custo) da resposta
    system_prompt: str = "You are a helpful assistant."
    provider_sort: ProviderSort = field(default_factory=ProviderSort)


config = ModelConfig()

# console.assert do JS só imprime um aviso; aqui o aviso também não interrompe,
# para que os testes que não usam a API (com mock) rodem sem chave.
if not config.api_key:
    print("⚠️  OPENROUTER_API_KEY não está definida no .env")
