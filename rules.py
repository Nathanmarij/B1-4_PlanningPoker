"""Compatibilité avec les anciens tests qui importent ``rules`` à la racine."""
from src.planning_poker.rules import evaluate_votes

__all__ = ["evaluate_votes"]
