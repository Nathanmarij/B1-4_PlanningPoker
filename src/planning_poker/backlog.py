"""!
@file backlog.py
@brief Chargement et validation des fichiers de backlog JSON.

Ce module accepte un backlog fourni sous forme de dictionnaire, de flux
texte ou de chemin de fichier, puis vérifie sa structure et ses User Stories.
"""
import json
from pathlib import Path


def validate_backlog(data):
    """!
    Vérifie et normalise la structure d’un backlog.
    
    @param data Dictionnaire issu du JSON, contenant une clé stories.
    @return Dictionnaire normalisé avec le projet et ses User Stories.
    @throws ValueError Si le backlog est vide, mal formé ou contient des identifiants en double.
    """
    if not isinstance(data, dict) or not isinstance(data.get("stories"), list):
        raise ValueError("Le JSON doit contenir une liste 'stories'.")
    if not data["stories"]:
        raise ValueError("Le backlog doit contenir au moins une User Story.")
    cleaned = []
    seen = set()
    for index, story in enumerate(data["stories"], start=1):
        if not isinstance(story, dict):
            raise ValueError(f"La User Story n°{index} doit être un objet JSON.")
        story_id = str(story.get("id", f"US-{index:02d}")).strip()
        title = str(story.get("title", "")).strip()
        description = str(story.get("description", "")).strip()
        if not title:
            raise ValueError(f"La User Story {story_id} doit avoir un titre.")
        if story_id in seen:
            raise ValueError(f"Identifiant de User Story en double : {story_id}.")
        seen.add(story_id)
        cleaned.append({"id": story_id, "title": title, "description": description,
                        "estimate": story.get("estimate")})
    return {"project": str(data.get("project", "Projet sans nom")), "stories": cleaned}


def load_backlog(source):
    """!
    Charge un backlog depuis différentes sources.
    
    @param source Dictionnaire, flux lisible ou chemin vers un fichier JSON.
    @return Backlog validé et normalisé par validate_backlog.
    @throws ValueError Si le contenu JSON ou la structure du backlog est invalide.
    @throws OSError Si le fichier indiqué ne peut pas être ouvert.
    """
    if isinstance(source, dict):
        return validate_backlog(source)
    if hasattr(source, "read"):
        raw = source.read()
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8-sig")
        return validate_backlog(json.loads(raw))
    path = Path(source)
    with path.open(encoding="utf-8-sig") as file:
        return validate_backlog(json.load(file))
