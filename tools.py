import os
import requests
from pathlib import Path
from datetime import datetime


def get_disk_usage(path: str) -> str:
    """Calcule la taille totale d'un dossier en Mo (récursif)."""
    try:
        p = Path(os.path.expanduser(path))
        if not p.exists():
            return f"Erreur : le chemin '{path}' n'existe pas."
        total = sum(f.stat().st_size for f in p.rglob("*") if f.is_file())
        size_mb = round(total / (1024 * 1024), 2)
        return f"{path} : {size_mb} Mo ({total:,} octets)"
    except Exception as e:
        return f"Erreur get_disk_usage : {e}"


def get_weather(city: str) -> str:
    """Renvoie la météo actuelle d'une ville via wttr.in."""
    try:
        response = requests.get(
            f"https://wttr.in/{city}?format=3",
            headers={"User-Agent": "curl/7.68.0"},
            timeout=8,
        )
        response.raise_for_status()
        return response.text.strip()
    except Exception as e:
        return f"Erreur get_weather : {e}"


def list_recent_files(path: str, n: int = 5) -> str:
    """Liste les n fichiers les plus récemment modifiés dans un dossier."""
    try:
        p = Path(os.path.expanduser(path))
        if not p.exists():
            return f"Erreur : le chemin '{path}' n'existe pas."
        files = [f for f in p.iterdir() if f.is_file()]
        if not files:
            return f"Aucun fichier trouvé dans '{path}'."
        files.sort(key=lambda f: f.stat().st_mtime, reverse=True)
        lines = []
        for f in files[:n]:
            mtime = datetime.fromtimestamp(f.stat().st_mtime).strftime("%d/%m/%Y %H:%M")
            lines.append(f"  {mtime}  {f.name}")
        return f"Les {min(n, len(files))} fichiers les plus récents dans {path} :\n" + "\n".join(lines)
    except Exception as e:
        return f"Erreur list_recent_files : {e}"
