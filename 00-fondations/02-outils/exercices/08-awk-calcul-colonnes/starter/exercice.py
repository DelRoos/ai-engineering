"""Exercice : transformer, parcourir et calculer sur des colonnes (awk, tr, head, tail).

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/08-awk-calcul-colonnes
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
    raise NotImplementedError(
        "À toi de jouer : gère le remplacement set1->set2, la suppression (-d) et la compression (-s)."
    )


def head_tail(lines: list[str], mode: str, n: int) -> list[str]:
    """Simule `head -n N`, `head -n -N`, `tail -n N` et `tail -n +N`."""
    raise NotImplementedError(
        "À toi de jouer : gère les modes 'head', 'head_drop_last', 'tail' et 'tail_from'."
    )


def awk_filter_and_sum(
    lines: list[str],
    delimiter: str = ";",
    min_amount: float = 0.0,
    amount_col: int = 3,
    label_col: int = 1,
    skip_header: bool = True,
) -> tuple[list[str], float]:
    """Simule `awk -F';' 'NR > 1 && $3 > min_amount { s += $3; print $1, $3 } END { print s }'`."""
    raise NotImplementedError(
        "À toi de jouer : saute l'en-tête si skip_header, découpe les colonnes, filtre et somme."
    )
