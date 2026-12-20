from itertools import count

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


class Criacao(BaseModel):
    titulo: str = Field(min_length=1)


class Atualizacao(Criacao):
    concluida: bool


class Tarefa(Atualizacao):
    id: int


app = FastAPI(title="Lista de tarefas")
tarefas: dict[int, Tarefa] = {}
identificadores = count(1)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
async def criar(dados: Criacao) -> Tarefa:
    tarefa = Tarefa(id=next(identificadores), titulo=dados.titulo, concluida=False)
    tarefas[tarefa.id] = tarefa
    return tarefa


@app.get("/tarefas")
async def listar() -> list[Tarefa]:
    return list(tarefas.values())


def buscar(id: int) -> Tarefa:
    if id not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefas[id]


@app.get("/tarefas/{id}")
async def consultar(id: int) -> Tarefa:
    return buscar(id)


@app.put("/tarefas/{id}")
async def atualizar(id: int, dados: Atualizacao) -> Tarefa:
    buscar(id)
    tarefas[id] = Tarefa(id=id, titulo=dados.titulo, concluida=dados.concluida)
    return tarefas[id]
