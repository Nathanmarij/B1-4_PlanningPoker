"""!
@file storage.py
@brief Sauvegarde et restauration des sessions au format JSON.
"""
import json
from pathlib import Path


def save_session(session, destination):
    """!
    Enregistre une session dans un fichier JSON.
    
    @param session Dictionnaire représentant l’état de la session.
    @param destination Chemin du fichier de sauvegarde.
    @return Chemin pathlib.Path du fichier créé.
    @throws OSError Si le fichier ne peut pas être écrit.
    """
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(session, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def load_session(source):
    """!
    Charge et contrôle une sauvegarde de session JSON.
    
    @param source Chemin de fichier ou flux lisible contenant le JSON.
    @return Dictionnaire représentant la session restaurée.
    @throws ValueError Si le JSON est invalide, incomplet ou incohérent.
    @throws OSError Si le fichier indiqué ne peut pas être lu.
    """
    path = Path(source) if isinstance(source, (str, Path)) else None
    if path is not None:
        data = json.loads(path.read_text(encoding="utf-8"))
    else:
        raw = source.read()
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8-sig")
        data = json.loads(raw)
    required = {"project", "stories", "participants", "rule", "story_index", "round_number", "votes", "revealed", "history"}
    if not isinstance(data, dict) or not required.issubset(data):
        raise ValueError("Fichier de sauvegarde invalide ou incomplet.")
    if data["rule"] not in {"strict", "median"} or not data["stories"]:
        raise ValueError("Règle ou backlog invalide dans la sauvegarde.")
    if not 0 <= data["story_index"] < len(data["stories"]):
        raise ValueError("Index de User Story invalide.")
    return data
