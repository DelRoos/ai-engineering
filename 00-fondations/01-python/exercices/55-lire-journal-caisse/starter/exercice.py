"""Exercice : lecture d'un journal de caisse en UTF-8.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/55-lire-journal-caisse
"""

from pathlib import Path


def read_lines_utf8(file_path: str | Path) -> list[str]:
    """Lit un fichier texte UTF-8 et renvoie les lignes utiles nettoyées."""
    raise NotImplementedError("À toi de jouer : ouvre le fichier avec with et encoding='utf-8'.")


def compute_cash_total(file_path: str | Path) -> int:
    """Additionne les montants (en FCFA) présents dans le journal de caisse."""
    raise NotImplementedError("À toi de jouer : extrais le montant après '|' et fais la somme.")


def count_keyword_entries(file_path: str | Path, keyword: str) -> int:
    """Compte les entrées valides dont le libellé contient le mot-clé (sans casse)."""
    raise NotImplementedError("À toi de jouer : compare le libellé en minuscules avec keyword.")
