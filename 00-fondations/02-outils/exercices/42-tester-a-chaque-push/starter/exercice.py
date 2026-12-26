"""Exercice : contrôler un workflow de tests et un dependabot.yml.

Complète les deux dernières fonctions, puis lance les tests depuis la racine du dépôt :
    python outils/check.py 00-fondations/02-outils/exercices/42-tester-a-chaque-push
"""

from __future__ import annotations

from pathlib import Path

import yaml


def read_yaml(path: Path) -> dict:
    """Lit un fichier YAML et renvoie son contenu sous forme de dictionnaire.

    Cette fonction est déjà écrite : ne la modifie pas.
    """
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    # PyYAML lit la clé « on » comme le booléen True : on lui rend son nom.
    if True in data:
        data["on"] = data.pop(True)
    return data


def find_workflow_defects(path: Path) -> list[str]:
    """Renvoie les codes des défauts d'un workflow de tests, dans l'ordre de l'énoncé."""
    raise NotImplementedError(
        "À toi de jouer : lis le fichier avec read_yaml(), récupère les steps du job, "
        "puis cherche chaque défaut du tableau."
    )


def find_dependabot_defects(path: Path, ecosystems: list[str]) -> list[str]:
    """Renvoie les codes des défauts d'un dependabot.yml, dans l'ordre de l'énoncé.

    `ecosystems` liste les familles de dépendances que le fichier doit surveiller.
    """
    raise NotImplementedError(
        "À toi de jouer : lis le fichier avec read_yaml(), puis contrôle la version, "
        "les familles demandées et l'intervalle de chaque élément."
    )
