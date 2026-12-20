"""Opérations simples sur une session d'estimation."""

from datetime import datetime, timezone
from copy import deepcopy
from .rules import evaluate_votes


def new_session(backlog, participants, rule):
    names = [name.strip() for name in participants if name.strip()]
    if len(names) < 2:
        raise ValueError("Il faut au moins deux participants.")
    if len({name.casefold() for name in names}) != len(names):
        raise ValueError("Les noms des participants doivent être uniques.")
    if rule not in {"strict", "median"}:
        raise ValueError("Règle de validation inconnue.")
    return {
        "project": backlog["project"], "stories": deepcopy(backlog["stories"]),
        "participants": names, "rule": rule, "story_index": 0,
        "round_number": 1, "votes": {}, "revealed": False,
        "history": [], "created_at": datetime.now(timezone.utc).isoformat(),
    }


def submit_vote(session, participant, vote):
    if session["revealed"]:
        raise ValueError("Les votes sont déjà révélés.")
    if participant not in session["participants"]:
        raise ValueError("Participant inconnu.")
    if participant in session["votes"]:
        raise ValueError("Ce participant a déjà voté pour ce tour.")
    if vote != "coffee" and (not isinstance(vote, int) or isinstance(vote, bool) or vote < 0):
        raise ValueError("Carte de vote invalide.")
    session["votes"][participant] = vote


def reveal_votes(session):
    if len(session["votes"]) != len(session["participants"]):
        raise ValueError("Tous les participants doivent voter avant la révélation.")
    session["revealed"] = True
    result, estimate = evaluate_votes(list(session["votes"].values()), session["rule"], session["round_number"])
    session["history"].append({
        "story_id": session["stories"][session["story_index"]]["id"],
        "round": session["round_number"], "votes": dict(session["votes"]),
        "result": result, "estimate": estimate,
    })
    if result == "validated":
        session["stories"][session["story_index"]]["estimate"] = estimate
    return result, estimate


def start_revote(session):
    if not session["revealed"]:
        raise ValueError("Il faut révéler les votes avant de recommencer.")
    session["round_number"] += 1
    session["votes"] = {}
    session["revealed"] = False


def next_story(session):
    current = session["stories"][session["story_index"]]
    if current.get("estimate") is None:
        raise ValueError("La User Story actuelle doit être estimée avant de continuer.")
    if session["story_index"] + 1 >= len(session["stories"]):
        return False
    session["story_index"] += 1
    session["round_number"] = 1
    session["votes"] = {}
    session["revealed"] = False
    return True
