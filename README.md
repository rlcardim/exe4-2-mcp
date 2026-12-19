# Exercício 4.2 — MCP server para a API de TODO list (4.1)

MCP server (stdio, FastMCP) que expõe duas tools e as implementa chamando a API REST do exercício 4.1 (`http://localhost:8000`).

| Tool | O que faz |
|---|---|
| `criar_tarefa(titulo)` | `POST /tarefas` e devolve a tarefa criada |
| `listar_tarefas()` | `GET /tarefas` e devolve a lista |

## Como rodar

1. Suba a API do 4.1 (store limpo): `uvicorn app.main:app --port 8000`
2. Neste repo: `pip install -r requirements.txt && python cliente_teste.py`
3. Validar: `autograde validar 4.2`

`cliente_teste.py` sobe o `servidor_mcp.py` via stdio e imprime um único envelope JSON (`tools`, `criar_resultado`, `listar_resultado`).

O código funciona com `mcp` 1.x (`FastMCP`) e 2.x (`MCPServer`).

## Reflexão

O MCP escondeu o HTTP: URL, verbo, status codes e formato do corpo da API deixam de importar — o agente só precisa saber que existe a tool `criar_tarefa(titulo)`.
