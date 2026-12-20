"""!
@file session.py
@brief Opérations métier sur une session de Planning Poker.

Le module initialise les sessions, enregistre les votes, révèle les résultats,
gère les revotes et permet de passer à la User Story suivante.
"""
from datetime import datetime, timezone
from copy import deepcopy
from .rules import evaluate_votes


def new_session(backlog, participants, rule):
    """!
    Crée et initialise une nouvelle session de Planning Poker.
    
    @param backlog Backlog normalisé contenant le projet et les User Stories.
    @param participants Liste des noms des participants.
    @param rule Règle de validation : strict ou median.
    @return Dictionnaire contenant l’état initial de la session.
    @throws ValueError Si moins de deux participants sont fournis, si leurs noms ne sont pas uniques ou si la règle est inconnue.
    """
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
    """!
    Enregistre le vote d’un participant pour le tour courant.
    
    @param session Session à mettre à jour.
    @param participant Nom du participant qui vote.
    @param vote Estimation entière positive ou chaîne coffee.
    @return None.
    @throws ValueError Si les votes sont révélés, si le participant est inconnu, a déjà voté ou fournit une carte invalide.
    """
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
    """!
    Révèle les votes et calcule le résultat du tour courant.
    
    @param session Session dans laquelle tous les participants ont voté.
    @return Couple (statut, estimation) renvoyé par evaluate_votes.
    @throws ValueError Si tous les participants n’ont pas encore voté ou si les données de vote ne permettent pas l’évaluation.
    """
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
    """!
    Prépare un nouveau tour de vote après la révélation.
    
    @param session Session à réinitialiser pour le tour suivant.
    @return None.
    @throws ValueError Si les votes du tour précédent n’ont pas été révélés.
    """
    if not session["revealed"]:
        raise ValueError("Il faut révéler les votes avant de recommencer.")
    session["round_number"] += 1
    session["votes"] = {}
    session["revealed"] = False


def next_story(session):
    """!
    Passe à la prochaine User Story du backlog.
    
    @param session Session dont l’estimation courante doit être validée.
    @return True si la session avance vers une autre User Story, False si aucune User Story suivante n’existe.
    @throws ValueError Si l’estimation courante n’est pas encore validée.
    """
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
