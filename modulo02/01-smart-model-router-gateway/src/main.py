"""Equivalente ao index.ts: liga o servidor."""
import uvicorn

from config import config
from openrouter_service import OpenRouterService
from server import create_app

app = create_app(OpenRouterService(config))

if __name__ == "__main__":
    print(f"server running at {config.port}  (documentação interativa: http://localhost:{config.port}/docs)")
    uvicorn.run(app, host="0.0.0.0", port=config.port)
