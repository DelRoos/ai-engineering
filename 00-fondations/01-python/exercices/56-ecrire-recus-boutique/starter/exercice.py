"""Exercice : écriture de reçus et journal des ventes.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/56-ecrire-recus-boutique
"""

from pathlib import Path


def write_receipt(
    file_path: str | Path,
    customer: str,
    items: list[tuple[str, int]],
) -> int:
    """Écrit un reçu formaté en UTF-8 (mode 'w') et renvoie le montant total."""
    raise NotImplementedError("À toi de jouer : écris le reçu avec open(..., 'w', encoding='utf-8').")


def append_sale_log(
    log_path: str | Path,
    date_str: str,
    customer: str,
    total: int,
) -> None:
    """Ajoute une vente à la fin du fichier journal (mode 'a', UTF-8)."""
    raise NotImplementedError("À toi de jouer : ajoute une ligne avec open(..., 'a', encoding='utf-8').")


def count_logged_sales(log_path: str | Path) -> int:
    """Compte le nombre de ventes enregistrées dans le journal."""
    raise NotImplementedError("À toi de jouer : compte les lignes non vides du journal.")
