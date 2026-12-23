"""Solution de référence : lire du JSON avec jq et enchaîner un pipeline complet.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations

import json
from pathlib import Path


def _format_jq_value(value: object, raw_output: bool) -> str:
    """Formate une valeur JSON comme `jq` (avec ou sans `-r`)."""
    if raw_output and isinstance(value, str):
        return value
    return json.dumps(value, ensure_ascii=False)


def jq_extract(
    data: list[dict[str, object]] | dict[str, object],
    field: str,
    index: int | None = None,
    raw_output: bool = False,
) -> list[str] | str:
    """Simule `jq '.[index] | .field'` ou `jq '.[] | .field'` (option `-r` si `raw_output=True`)."""
    if index is not None:
        if not isinstance(data, list):
            raise ValueError("Un indice ne peut s'appliquer qu'à un tableau JSON (list).")
        if index >= len(data) or index < -len(data):
            value: object = None
        else:
            item = data[index]
            value = item.get(field) if isinstance(item, dict) else None
        return _format_jq_value(value, raw_output)

    if isinstance(data, dict):
        return [_format_jq_value(data.get(field), raw_output)]

    return [
        _format_jq_value(item.get(field) if isinstance(item, dict) else None, raw_output)
        for item in data
    ]


def jq_select(
    data: list[dict[str, object]],
    key: str,
    min_value: float | None = None,
    equals_value: str | float | None = None,
) -> list[dict[str, object]]:
    """Simule `jq '.[] | select(...)'` sur une liste d'objets JSON."""
    if min_value is None and equals_value is None:
        raise ValueError("Indique au moins min_value ou equals_value pour filtrer.")

    selected: list[dict[str, object]] = []
    for item in data:
        if key not in item:
            continue
        val = item[key]
        if min_value is not None and (
            not isinstance(val, (int, float)) or isinstance(val, bool) or val < min_value
        ):
            continue
        if equals_value is not None and val != equals_value:
            continue
        selected.append(item)
    return selected


def process_cooperative_pipeline(
    json_path: Path,
    ville: str,
    min_poids: float,
) -> dict[str, object]:
    """Enchaîne filtrage `jq`, tri `sort`, comptage `uniq -c` et somme sur `lots.json`."""
    raw = json.loads(json_path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise TypeError("Le fichier JSON doit contenir un tableau d'objets.")

    par_ville = jq_select(raw, "ville", equals_value=ville)
    filtrés = jq_select(par_ville, "poids_kg", min_value=min_poids)

    codes = sorted(str(lot["lot"]) for lot in filtrés if "lot" in lot)
    poids_total = sum(float(lot["poids_kg"]) for lot in filtrés)

    comptage: dict[str, int] = {}
    for produit in sorted(str(lot["produit"]) for lot in filtrés if "produit" in lot):
        comptage[produit] = comptage.get(produit, 0) + 1

    return {
        "total_lots": len(filtrés),
        "poids_total": poids_total,
        "codes": codes,
        "produits": comptage,
    }
