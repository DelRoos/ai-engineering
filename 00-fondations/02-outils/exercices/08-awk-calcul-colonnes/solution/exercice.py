"""Solution de référence : transformer, parcourir et calculer sur des colonnes (awk, tr, head, tail).

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations


def tr_transform(
    text: str,
    set1: str = "",
    set2: str = "",
    delete: bool = False,
    squeeze: bool = False,
) -> str:
    """Simule `tr` (`tr set1 set2`, `tr -d set1`, `tr -s set1`)."""
    if delete:
        if not set1:
            raise ValueError("set1 est requis avec delete=True.")
        result = "".join(ch for ch in text if ch not in set1)
    elif set1 and set2:
        table = {ch: set2[min(idx, len(set2) - 1)] for idx, ch in enumerate(set1)}
        result = "".join(table.get(ch, ch) for ch in text)
    elif squeeze and set1:
        result = text
    else:
        raise ValueError("Indique set1 et set2, ou active delete/squeeze avec set1.")

    if squeeze:
        target = set(set2 if (set1 and set2 and not delete) else set1)
        if not target:
            raise ValueError("Aucun caractère cible à compresser pour squeeze=True.")
        compressed: list[str] = []
        for ch in result:
            if ch in target and compressed and compressed[-1] == ch:
                continue
            compressed.append(ch)
        result = "".join(compressed)

    return result


def head_tail(lines: list[str], mode: str, n: int) -> list[str]:
    """Simule `head -n N`, `head -n -N`, `tail -n N` et `tail -n +N`."""
    if mode == "head":
        if n < 0:
            raise ValueError("n doit être positif ou nul pour head.")
        return list(lines[:n])
    if mode == "head_drop_last":
        if n < 0:
            raise ValueError("n doit être positif ou nul pour head_drop_last.")
        return list(lines) if n == 0 else list(lines[:-n])
    if mode == "tail":
        if n < 0:
            raise ValueError("n doit être positif ou nul pour tail.")
        return [] if n == 0 else list(lines[-n:])
    if mode == "tail_from":
        if n < 1:
            raise ValueError("n doit être supérieur ou égal à 1 pour tail_from.")
        return list(lines[n - 1 :])
    raise ValueError(f"Mode inconnu : {mode!r}")


def awk_filter_and_sum(
    lines: list[str],
    delimiter: str = ";",
    min_amount: float = 0.0,
    amount_col: int = 3,
    label_col: int = 1,
    skip_header: bool = True,
) -> tuple[list[str], float]:
    """Simule `awk -F';' 'NR > 1 && $3 > min_amount { s += $3; print $1, $3 } END { print s }'`."""
    if amount_col < 1 or label_col < 1:
        raise ValueError("Les numéros de colonnes commencent à 1.")

    selected: list[str] = []
    total = 0.0
    for nr, line in enumerate(lines, start=1):
        if skip_header and nr == 1:
            continue
        parts = line.split(delimiter) if delimiter else line.split()
        if max(amount_col, label_col) > len(parts):
            raise ValueError(f"Ligne {nr} trop courte : {line!r}")
        amount = float(parts[amount_col - 1])
        if amount > min_amount:
            selected.append(f"{parts[label_col - 1]} {parts[amount_col - 1]}")
            total += amount
    return selected, total
