"""Solution de référence : pipeline de générateurs pour les transactions Mobile Money.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from collections.abc import Iterable, Iterator
from typing import Any


def parse_transactions(lines: Iterable[str]) -> Iterator[dict[str, Any]]:
    """Transforme un flux de lignes 'ID;VILLE;MONTANT;STATUT' en dictionnaires."""
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        tx_id, city, amount_text, status = (part.strip() for part in stripped.split(";"))
        yield {
            "id": tx_id,
            "city": city,
            "amount": int(amount_text),
            "status": status,
        }


def filter_completed(
    transactions: Iterable[dict[str, Any]],
    min_amount: int = 0,
) -> Iterator[dict[str, Any]]:
    """Ne garde que les transactions au statut 'OK' d'un montant >= `min_amount`."""
    for tx in transactions:
        if tx["status"] == "OK" and tx["amount"] >= min_amount:
            yield tx


def total_by_city(lines: Iterable[str], target_city: str, min_amount: int = 0) -> int:
    """Calcule le total des transactions validées pour une ville via un pipeline."""
    parsed = parse_transactions(lines)
    completed = filter_completed(parsed, min_amount=min_amount)
    return sum(tx["amount"] for tx in completed if tx["city"] == target_city)
