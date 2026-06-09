# mon-serveur-mcp

Serveur MCP local exposant 3 outils : taille disque, météo, fichiers récents.

## Installation

```bash
pip install mcp requests
```

## Lancer le serveur

```bash
python server.py
```

## Config Claude Desktop (Windows)

Fichier : `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "mon-serveur": {
      "command": "python",
      "args": ["C:\\Users\\Ahmed\\Downloads\\mon_serveur_mcp\\server.py"]
    }
  }
}
```

## Config Cursor

Fichier : `~/.cursor/mcp.json`

```json
{
  "mcpServers": {
    "mon-serveur": {
      "command": "python",
      "args": ["C:\\Users\\Ahmed\\Downloads\\mon_serveur_mcp\\server.py"]
    }
  }
}
```

## 3 questions de test

- "Quelle taille fait mon dossier Downloads ?"
- "Quel temps fait-il à Paris ?"
- "Quels sont les 5 fichiers les plus récents dans C:/Users/Ahmed/Documents ?"
