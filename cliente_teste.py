import asyncio
import json
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def _parse(result):
    """Extrai o JSON de um CallToolResult, tolerando variações do SDK."""
    sc = getattr(result, "structuredContent", None)
    if sc is not None:
        # tools que devolvem list vêm embrulhadas em {"result": [...]}
        if isinstance(sc, dict) and set(sc) == {"result"}:
            return sc["result"]
        return sc
    textos = [json.loads(c.text) for c in result.content if getattr(c, "text", None)]
    # list[...] pode vir como um item de texto por elemento
    if len(textos) == 1:
        return textos[0]
    return textos


def _como_lista(valor):
    return valor if isinstance(valor, list) else [valor]


async def main() -> dict:
    params = StdioServerParameters(command=sys.executable, args=["servidor_mcp.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            nomes = [t.name for t in tools.tools]

            criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            listar = await session.call_tool("listar_tarefas", {})

            return {
                "tools": nomes,
                "criar_resultado": _parse(criar),
                "listar_resultado": _como_lista(_parse(listar)),
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))
