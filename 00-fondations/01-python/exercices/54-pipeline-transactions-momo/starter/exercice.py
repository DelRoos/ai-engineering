"""Exercice : pipeline de générateurs pour les transactions Mobile Money.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/54-pipeline-transactions-momo
"""

from collections.abc import Iterable, Iterator
from typing import Any


def parse_transactions(lines: Iterable[str]) -> Iterator[dict[str, Any]]:
    """Transforme un flux de lignes 'ID;VILLE;MONTANT;STATUT' en dictionnaires."""
    raise NotImplementedError("À toi de jouer : lis chaque ligne non vide et fais yield du dictionnaire.")


def filter_completed(
    transactions: Iterable[dict[str, Any]],
    min_amount: int = 0,
) -> Iterator[dict[str, Any]]:
    """Ne garde que les transactions au statut 'OK' d'un montant >= `min_amount`."""
    raise NotImplementedError("À toi de jouer : filtre les transactions avec yield.")


def total_by_city(lines: Iterable[str], target_city: str, min_amount: int = 0) -> int:
    """Calcule le total des transactions validées pour une ville via un pipeline."""
    raise NotImplementedError("À toi de jouer : enchaîne parse_transactions, filter_completed et sum().")
