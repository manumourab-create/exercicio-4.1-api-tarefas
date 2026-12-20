"""Teste de integração. Inicie uma instância vazia da API antes de executar."""
import json
from unittest import TestCase, main
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def requisicao(metodo, rota, corpo=None):
    dados = json.dumps(corpo).encode() if corpo is not None else None
    req = Request("http://localhost:8000" + rota, data=dados, method=metodo)
    req.add_header("Content-Type", "application/json")
    try:
        with urlopen(req, timeout=5) as resposta:
            return resposta.status, json.load(resposta)
    except HTTPError as erro:
        with erro:
            return erro.code, json.load(erro)


class TesteAPI(TestCase):
    def test_ciclo_de_tarefas(self):
        self.assertEqual(requisicao("GET", "/health"), (200, {"status": "ok"}))
        self.assertEqual(requisicao("GET", "/tarefas"), (200, []))
        self.assertEqual(requisicao("POST", "/tarefas", {})[0], 422)
        primeira = {"id": 1, "titulo": "Ler capítulo", "concluida": False}
        segunda = {"id": 2, "titulo": "Revisar", "concluida": False}
        for tarefa in (primeira, segunda):
            status, criada = requisicao("POST", "/tarefas", {"titulo": tarefa["titulo"]})
            self.assertEqual((status, criada), (201, tarefa))
        self.assertEqual(requisicao("GET", "/tarefas/1"), (200, primeira))
        mudanca = {"titulo": "Ler capítulo 1", "concluida": True}
        atualizada = {"id": 1, **mudanca}
        self.assertEqual(requisicao("PUT", "/tarefas/1", mudanca), (200, atualizada))
        self.assertEqual(requisicao("GET", "/tarefas/1"), (200, atualizada))
        self.assertEqual(requisicao("GET", "/tarefas/3")[0], 404)
        self.assertEqual(requisicao("PUT", "/tarefas/3", mudanca)[0], 404)
        self.assertEqual(requisicao("GET", "/tarefas"), (200, [atualizada, segunda]))


if __name__ == "__main__":
    main()
