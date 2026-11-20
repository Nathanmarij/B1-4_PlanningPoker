from rules import evaluate_votes


def test_CA_03_1_strict_unanimite_premier_tour():
    # Préparer
    votes = [5, 5, 5]

    # Agir
    resultat = evaluate_votes(votes, "strict", 1)

    # Vérifier
    assert resultat == ("validated", 5)


def test_CA_03_2_strict_desaccord_premier_tour():
    # Préparer
    votes = [5, 5, 8]

    # Agir
    resultat = evaluate_votes(votes, "strict", 1)

    # Vérifier
    assert resultat == ("revote", None)


def test_CA_03_3_strict_unanimite_deuxieme_tour():
    # Préparer
    votes = [8, 8, 8]

    # Agir
    resultat = evaluate_votes(votes, "strict", 2)

    # Vérifier
    assert resultat == ("validated", 8)


def test_CA_04_1_mediane_desaccord_premier_tour():
    # Préparer
    votes = [3, 5, 8]

    # Agir
    resultat = evaluate_votes(votes, "median", 1)

    # Vérifier
    assert resultat == ("revote", None)


def test_CA_04_2_mediane_trois_votes_deuxieme_tour():
    # Préparer
    votes = [3, 5, 8]

    # Agir
    resultat = evaluate_votes(votes, "median", 2)

    # Vérifier
    assert resultat == ("validated", 5)


def test_CA_04_3_mediane_nombre_pair_arrondi_superieur():
    # Préparer
    votes = [3, 5, 8, 8]

    # Agir
    resultat = evaluate_votes(votes, "median", 2)

    # Vérifier
    assert resultat == ("validated", 7)
