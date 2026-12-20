# Exercício 4.1 · API REST de tarefas

Rosy Emannuele Moura dos Santos Bomfim · IDP-TD 2026

A [API](app/main.py) permite cadastrar uma tarefa, consultar a lista e marcar o que já foi feito. O [servidor MCP do exercício 4.2](https://github.com/manumourab-create/exercicio-4.2-mcp-tarefas) usa os mesmos dados.

## Executar localmente

Na pasta do projeto, com Python 3.10 ou superior, inicie a API em um único processo.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Abra a [documentação interativa](http://localhost:8000/docs) para testar as rotas.

| Método e caminho | Entrada | Resposta em caso de sucesso |
| --- | --- | --- |
| `GET /health` | Sem corpo | 200 e `{"status":"ok"}` |
| `POST /tarefas` | `{"titulo":"Ler capítulo"}` | 201 e a tarefa com identificador e `concluida` igual a `false` |
| `GET /tarefas` | Sem corpo | 200 e a lista de tarefas |
| `GET /tarefas/1` | Identificador no caminho | 200 e a primeira tarefa |
| `PUT /tarefas/1` | `{"titulo":"Ler capítulo 1","concluida":true}` | 200 e a tarefa atualizada com o mesmo identificador |

## Decisões de implementação

O FastAPI usa os modelos do Pydantic para validar o corpo de cada requisição e gerar a documentação. Por exemplo, a criação exige um título e a atualização exige também o estado de conclusão. Um corpo inválido recebe o código 422.

Um dicionário em memória permite localizar cada tarefa por identificador. A consulta individual e a atualização usam a mesma função de busca para retornar 404 quando o identificador não existe. Reiniciar o processo apaga as tarefas e reinicia a numeração em 1, como pede o [roteiro da disciplina](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_4.1.md).

## Testar e validar

Com a API recém-iniciada, execute `python3 test_api.py -v` em um segundo terminal. O [teste](test_api.py) cria duas tarefas e verifica a leitura, a atualização e os erros de entrada e de identificador.

Pare a API com Ctrl+C e inicie-a novamente antes de executar `autograde validar 4.1`. Cada validação precisa começar com a lista vazia.
