from fastapi import FastAPI

app = FastAPI(title="Lista de tarefas")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
