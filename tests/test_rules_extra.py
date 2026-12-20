import pytest
from rules import evaluate_votes


def test_strict_desaccord_deuxieme_tour():
    assert evaluate_votes([3, 5, 8], "strict", 2) == ("revote", None)


def test_mediane_unanimite_premier_tour():
    assert evaluate_votes([5, 5, 5], "median", 1) == ("validated", 5)


def test_empty_votes_require_revote():
    assert evaluate_votes([], "strict", 1) == ("revote", None)


def test_unknown_rule_raises():
    with pytest.raises(ValueError):
        evaluate_votes([3], "unknown", 1)


def test_mixed_coffee_and_points_requires_revote():
    assert evaluate_votes(["coffee", 5], "median", 2) == ("revote", None)
