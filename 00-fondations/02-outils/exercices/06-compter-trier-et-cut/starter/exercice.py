"""Exercice : compter, trier et extraire des colonnes (wc, sort, uniq, cut).

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/06-compter-trier-et-cut
"""

from __future__ import annotations


def wc_stats(text: str) -> tuple[int, int, int, int]:
    """Simule `wc` et renvoie `(lignes, mots, caracteres, octets)`."""
    raise NotImplementedError(
        "À toi de jouer : compte les '\\n', les mots (split), len(text) et len(text.encode('utf-8'))."
    )


def sort_and_uniq(
    lines: list[str],
    delimiter: str | None = None,
    key_col: int | None = None,
    numeric: bool = False,
    reverse: bool = False,
    count_uniq: bool = False,
) -> list[str]:
    """Simule `sort` (options `-t`, `-k`, `-n`, `-r`) suivi éventuellement de `uniq -c`."""
    raise NotImplementedError(
        "À toi de jouer : trie lines selon key_col/numeric/reverse, puis regroupe si count_uniq=True."
    )


def cut_fields(
    lines: list[str],
    delimiter: str = "\t",
    fields: list[int] | None = None,
    only_delimited: bool = False,
) -> list[str]:
    """Simule `cut -d <delimiter> -f <fields>` (et `-s` si `only_delimited=True`)."""
    raise NotImplementedError(
        "À toi de jouer : découpe chaque ligne selon delimiter et garde les champs demandés."
    )
