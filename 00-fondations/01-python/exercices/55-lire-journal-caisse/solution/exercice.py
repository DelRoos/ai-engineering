"""Solution de référence : lecture d'un journal de caisse en UTF-8.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from pathlib import Path


def read_lines_utf8(file_path: str | Path) -> list[str]:
    """Lit un fichier texte UTF-8 et renvoie les lignes utiles nettoyées."""
    lines: list[str] = []
    # On ouvre le fichier avec with pour garantir sa fermeture automatique.
    with open(file_path, "r", encoding="utf-8") as file:
        for raw_line in file:
            cleaned = raw_line.strip()
            # On ignore les lignes vides et les commentaires commençant par #.
            if not cleaned or cleaned.startswith("#"):
                continue
            lines.append(cleaned)
    return lines


def compute_cash_total(file_path: str | Path) -> int:
    """Additionne les montants (en FCFA) présents dans le journal de caisse."""
    total = 0
    for line in read_lines_utf8(file_path):
        _, amount_text = line.split("|")
        total += int(amount_text.strip())
    return total


def count_keyword_entries(file_path: str | Path, keyword: str) -> int:
    """Compte les entrées valides dont le libellé contient le mot-clé (sans casse)."""
    needle = keyword.strip().lower()
    if not needle:
        return 0
    count = 0
    for line in read_lines_utf8(file_path):
        label, _ = line.split("|")
        if needle in label.strip().lower():
            count += 1
    return count
