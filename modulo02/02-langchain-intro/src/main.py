"""Equivalente ao index.ts: liga o servidor."""
import uvicorn

from server import create_app

app = create_app()

if __name__ == "__main__":
    print("server running at 3000  (http://localhost:3000/docs)")
    uvicorn.run(app, host="0.0.0.0", port=3000)
