"""Solution de référence : compter, trier et extraire des colonnes (wc, sort, uniq, cut).

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations


def wc_stats(text: str) -> tuple[int, int, int, int]:
    """Simule `wc` et renvoie `(lignes, mots, caracteres, octets)`."""
    lines = text.count("\n")
    words = len(text.split())
    chars = len(text)
    byte_count = len(text.encode("utf-8"))
    return lines, words, chars, byte_count


def sort_and_uniq(
    lines: list[str],
    delimiter: str | None = None,
    key_col: int | None = None,
    numeric: bool = False,
    reverse: bool = False,
    count_uniq: bool = False,
) -> list[str]:
    """Simule `sort` (options `-t`, `-k`, `-n`, `-r`) suivi éventuellement de `uniq -c`."""
    if key_col is not None and key_col < 1:
        raise ValueError("key_col doit être supérieur ou égal à 1.")

    def _sort_key(line: str) -> tuple[float | str, str]:
        if key_col is None:
            raw = line
        else:
            parts = line.split(delimiter) if delimiter is not None else line.split()
            raw = parts[key_col - 1] if key_col - 1 < len(parts) else ""
        if numeric:
            try:
                return (float(raw), line)
            except ValueError as exc:
                raise ValueError(f"Valeur non numérique pour le tri : {raw!r}") from exc
        return (raw, line)

    sorted_lines = sorted(lines, key=_sort_key, reverse=reverse)
    if not count_uniq:
        return sorted_lines

    counted: list[str] = []
    for line in sorted_lines:
        if counted and counted[-1][1] == line:
            prev_count, _ = counted[-1]
            counted[-1] = (prev_count + 1, line)  # type: ignore[assignment]
        else:
            counted.append((1, line))  # type: ignore[arg-type]
    return [f"{cnt} {val}" for cnt, val in counted]


def cut_fields(
    lines: list[str],
    delimiter: str = "\t",
    fields: list[int] | None = None,
    only_delimited: bool = False,
) -> list[str]:
    """Simule `cut -d <delimiter> -f <fields>` (et `-s` si `only_delimited=True`)."""
    if len(delimiter) != 1:
        raise ValueError("Le délimiteur doit être un caractère unique.")
    if not fields:
        raise ValueError("La liste fields doit contenir au moins un numéro de colonne.")
    if any(col < 1 for col in fields):
        raise ValueError("Les numéros de colonnes commencent à 1.")

    # cut écrit toujours les champs dans l'ordre d'origine et sans doublon.
    selected = sorted(set(fields))
    result: list[str] = []
    for line in lines:
        if delimiter not in line:
            if not only_delimited:
                result.append(line)
            continue
        parts = line.split(delimiter)
        kept = [parts[col - 1] for col in selected if col - 1 < len(parts)]
        result.append(delimiter.join(kept))
    return result
