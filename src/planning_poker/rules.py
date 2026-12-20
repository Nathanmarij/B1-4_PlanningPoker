"""!
@file rules.py
@brief Application des règles de validation des votes Planning Poker.

Deux règles sont disponibles : stricte (unanimité) et médiane (après un
premier tour obligatoirement unanime). La carte café permet de demander une pause.
"""
from numbers import Real


def evaluate_votes(votes, rule, round_number):
    """!
    Évalue les votes selon la règle de validation sélectionnée.
    
    @param votes Liste des estimations numériques ou de la valeur coffee.
    @param rule Règle à appliquer : strict ou median.
    @param round_number Numéro du tour de vote, à partir de 1.
    @return Couple (statut, estimation) : validated, revote ou coffee.
    @throws ValueError Si la règle, le numéro de tour ou un vote est invalide.
    
    La règle stricte exige l’unanimité à chaque tour. La règle médiane exige l’unanimité au premier tour, puis retient la médiane arrondie à l’entier supérieur lorsqu’un nombre pair de votes est fourni.
    """
    if rule not in {"strict", "median"}:
        raise ValueError(f"Règle inconnue : {rule}")
    if not isinstance(round_number, int) or isinstance(round_number, bool) or round_number < 1:
        raise ValueError("Le numéro du tour doit être un entier positif.")
    if not votes:
        return ("revote", None)

    if any(vote == "coffee" for vote in votes):
        if all(vote == "coffee" for vote in votes):
            return ("coffee", None)
        return ("revote", None)

    if any(not isinstance(vote, Real) or isinstance(vote, bool) or vote < 0 for vote in votes):
        raise ValueError("Les votes doivent être des nombres positifs ou la carte café.")

    unanimous = all(vote == votes[0] for vote in votes)
    if rule == "strict":
        return ("validated", votes[0]) if unanimous else ("revote", None)

    if round_number == 1:
        return ("validated", votes[0]) if unanimous else ("revote", None)

    ordered = sorted(votes)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        median = ordered[middle]
    else:
        median = (ordered[middle - 1] + ordered[middle]) / 2
    return ("validated", int(median + 0.5))
