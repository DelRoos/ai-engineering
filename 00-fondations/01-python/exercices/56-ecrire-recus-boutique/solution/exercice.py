"""Solution de référence : écriture de reçus et journal des ventes.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from pathlib import Path


def write_receipt(
    file_path: str | Path,
    customer: str,
    items: list[tuple[str, int]],
) -> int:
    """Écrit un reçu formaté en UTF-8 (mode 'w') et renvoie le montant total."""
    total = sum(price for _, price in items)
    lines = [f"Client : {customer}\n"]
    for name, price in items:
        lines.append(f"- {name} : {price} FCFA\n")
    lines.append(f"Total : {total} FCFA\n")

    # Le mode 'w' crée ou remplace le fichier ; l'encodage UTF-8 préserve les accents.
    with open(file_path, "w", encoding="utf-8") as file:
        file.writelines(lines)
    return total


def append_sale_log(
    log_path: str | Path,
    date_str: str,
    customer: str,
    total: int,
) -> None:
    """Ajoute une vente à la fin du fichier journal (mode 'a', UTF-8)."""
    with open(log_path, "a", encoding="utf-8") as file:
        file.write(f"{date_str};{customer};{total}\n")


def count_logged_sales(log_path: str | Path) -> int:
    """Compte le nombre de ventes enregistrées dans le journal."""
    if not Path(log_path).exists():
        return 0
    count = 0
    with open(log_path, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                count += 1
    return count
