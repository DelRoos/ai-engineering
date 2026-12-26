"""Exercice : lire un workflow et construire son badge.

Complète summarize_workflow et build_badge, puis lance les tests depuis la racine du dépôt :
    python outils/check.py 00-fondations/02-outils/exercices/40-lire-un-workflow-et-son-badge

La fonction load_workflow est déjà écrite : ne la modifie pas.
"""

from __future__ import annotations

import yaml


def load_workflow(text: str) -> dict:
    """Transforme le texte YAML d'un workflow en dictionnaire Python (déjà écrite).

    Lève ValueError si le texte n'est pas du YAML valide, ou s'il ne contient
    pas des clés et des valeurs.
    """
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as error:
        raise ValueError(f"Ce texte n'est pas du YAML valide : {error}") from error
    has_keys = isinstance(data, dict)
    if not has_keys:
        raise ValueError(
            "Un workflow doit contenir des clés, comme « on: » et « jobs: »."
        )
    # PyYAML lit la clé « on » comme la valeur True : on lui rend son nom.
    if True in data:
        data["on"] = data.pop(True)
    return data


def summarize_workflow(text: str) -> dict:
    """Résume un workflow : ses events, ses jobs et les actions qu'il utilise.

    Lève ValueError si « on » ou « jobs » est absent ou vide.
    """
    raise NotImplementedError(
        "À toi de jouer : lis le texte avec load_workflow, puis range les events, "
        "les jobs et les actions dans un dictionnaire."
    )


def build_badge(
    account: str, repository: str, workflow_file: str, branch: str | None = None
) -> str:
    """Renvoie la ligne Markdown qui affiche le badge d'un workflow.

    Lève ValueError si workflow_file n'est pas un simple nom de fichier
    en « .yml » ou « .yaml ».
    """
    raise NotImplementedError(
        "À toi de jouer : construis l'adresse du badge morceau par morceau, "
        "puis place-la dans une image Markdown."
    )
