"""!
@file rules.py
@brief Module de compatibilité pour les anciens imports de evaluate_votes.

La fonction métier est implémentée dans planning_poker.rules.
"""
from src.planning_poker.rules import evaluate_votes

__all__ = ["evaluate_votes"]
