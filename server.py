import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
from tools import get_disk_usage, get_weather, list_recent_files

app = Server("mon-serveur-mcp")


@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="get_disk_usage",
            description="Calcule la taille totale d'un dossier en Mo.",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Chemin du dossier, ex: ~/Downloads ou C:/Users/Ahmed",
                    }
                },
                "required": ["path"],
            },
        ),
        Tool(
            name="get_weather",
            description="Renvoie la météo actuelle d'une ville (température, conditions).",
            inputSchema={
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Nom de la ville, ex: Paris, Lyon, Marseille",
                    }
                },
                "required": ["city"],
            },
        ),
        Tool(
            name="list_recent_files",
            description="Liste les fichiers les plus récemment modifiés dans un dossier.",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Chemin du dossier à analyser",
                    },
                    "n": {
                        "type": "integer",
                        "description": "Nombre de fichiers à retourner (défaut : 5)",
                        "default": 5,
                    },
                },
                "required": ["path"],
            },
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "get_disk_usage":
        result = get_disk_usage(arguments["path"])
    elif name == "get_weather":
        result = get_weather(arguments["city"])
    elif name == "list_recent_files":
        result = list_recent_files(
            arguments["path"],
            arguments.get("n", 5),
        )
    else:
        result = f"Erreur : outil inconnu '{name}'"

    return [TextContent(type="text", text=result)]


async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())
