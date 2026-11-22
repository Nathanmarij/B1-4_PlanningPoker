
def evaluate_votes(votes, rule, round_number):
    """
    Évalue les votes selon la règle choisie et le numéro du tour.

    Retourne :
    - ("validated", valeur) si les votes sont validés
    - ("revote", None) si un nouveau vote est nécessaire
    """

    # Vérifier qu'il y a des votes
    if not votes:
        return ("revote", None)

    # Règle stricte : tous les votes doivent être identiques
    if rule == "strict":
        if all(vote == votes[0] for vote in votes):
            return ("validated", votes[0])
        else:
            return ("revote", None)

    # Règle médiane
    elif rule == "median":

        # Au premier tour, les votes doivent être identiques
        if round_number == 1:
            if all(vote == votes[0] for vote in votes):
                return ("validated", votes[0])
            else:
                return ("revote", None)

        # À partir du deuxième tour, on calcule la médiane
        else:
            votes_sorted = sorted(votes)
            n = len(votes_sorted)

            # Nombre impair : la valeur centrale est la médiane
            if n % 2 == 1:
                median = votes_sorted[n // 2]

            # Nombre pair : moyenne des deux valeurs centrales
            else:
                median = (votes_sorted[n // 2 - 1] + votes_sorted[n // 2]) / 2

            # Arrondi à l'entier supérieur
            median = int(median + 0.5)

            return ("validated", median)

    # Règle inconnue
    else:
        raise ValueError(f"Règle inconnue : {rule}")
