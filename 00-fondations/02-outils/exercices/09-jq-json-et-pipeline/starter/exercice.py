"""Exercice : lire du JSON avec jq et enchaîner un pipeline complet.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/09-jq-json-et-pipeline
"""

from __future__ import annotations

from pathlib import Path


def jq_extract(
    data: list[dict[str, object]] | dict[str, object],
    field: str,
    index: int | None = None,
    raw_output: bool = False,
) -> list[str] | str:
    """Simule `jq '.[index] | .field'` ou `jq '.[] | .field'` (option `-r` si `raw_output=True`)."""
    raise NotImplementedError(
        "À toi de jouer : extrais le champ demandé et formate avec ou sans guillemets (-r)."
    )


def jq_select(
    data: list[dict[str, object]],
    key: str,
    min_value: float | None = None,
    equals_value: str | float | None = None,
) -> list[dict[str, object]]:
    """Simule `jq '.[] | select(...)'` sur une liste d'objets JSON."""
    raise NotImplementedError(
        "À toi de jouer : filtre les objets selon min_value (>=) et/ou equals_value (==)."
    )


def process_cooperative_pipeline(
    json_path: Path,
    ville: str,
    min_poids: float,
) -> dict[str, object]:
    """Enchaîne filtrage `jq`, tri `sort`, comptage `uniq -c` et somme sur `lots.json`."""
    raise NotImplementedError(
        "À toi de jouer : lis json_path, filtre par ville et poids, trie les codes et compte les produits."
    )
