"""!
@file export.py
@brief Export des estimations finales d'une session au format JSON.
"""
import json
from pathlib import Path


def export_results(session, destination):
    """!
    Exporte les estimations et l’historique d’une session en JSON.
    
    @param session Dictionnaire représentant la session à exporter.
    @param destination Chemin du fichier JSON de destination.
    @return Chemin pathlib.Path du fichier créé.
    @throws OSError Si le fichier ne peut pas être écrit.
    """
    result = {
        "project": session["project"],
        "rule": session["rule"],
        "participants": session["participants"],
        "stories": [
            {"id": story["id"], "title": story["title"], "estimate": story.get("estimate")}
            for story in session["stories"]
        ],
        "history": session["history"],
    }
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return path
