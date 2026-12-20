"""Règles de validation des estimations Planning Poker."""

from numbers import Real


def evaluate_votes(votes, rule, round_number):
    """Évalue une liste de votes.

    Retourne ``("validated", valeur)``, ``("revote", None)`` ou
    ``("coffee", None)`` lorsque tous les participants demandent une pause.
    Les cartes café mélangées à des estimations numériques imposent un revote.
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
