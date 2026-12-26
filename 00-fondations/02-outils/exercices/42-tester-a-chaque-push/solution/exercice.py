"""Solution de référence : contrôler un workflow de tests et un dependabot.yml."""

from __future__ import annotations

from pathlib import Path

import yaml


def read_yaml(path: Path) -> dict:
    """Lit un fichier YAML et renvoie son contenu sous forme de dictionnaire."""
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    # PyYAML lit la clé « on » comme le booléen True : on lui rend son nom.
    if True in data:
        data["on"] = data.pop(True)
    return data


def _find_step(steps: list[dict], key: str, text: str) -> int | None:
    """Renvoie la position du premier step dont la clé `key` contient `text`.

    `key` vaut "uses" ou "run". Renvoie None si aucun step ne convient.
    """
    for position, step in enumerate(steps):
        # Un step a « uses » ou « run », jamais les deux : get() évite KeyError.
        if text in step.get(key, ""):
            return position
    return None


def _python_version(steps: list[dict]) -> str | float | None:
    """Renvoie la version demandée à setup-python, ou None si elle manque."""
    position = _find_step(steps, "uses", "actions/setup-python@")
    if position is None:
        return None
    options = steps[position].get("with", {})
    return options.get("python-version")


def find_workflow_defects(path: Path) -> list[str]:
    """Renvoie les codes des défauts d'un workflow de tests, dans l'ordre de l'énoncé."""
    workflow = read_yaml(path)
    # Le workflow a un seul job, dont on ne connaît pas le nom.
    jobs = list(workflow["jobs"].values())
    steps = jobs[0]["steps"]
    defects = []

    checkout = _find_step(steps, "uses", "actions/checkout@")
    install = _find_step(steps, "run", "pip install -r")
    if checkout is None:
        defects.append("checkout-absent")
    elif install is not None and checkout > install:
        defects.append("checkout-trop-tard")

    # Sans guillemets, YAML lit un nombre : 3.10 deviendrait 3.1.
    if not isinstance(_python_version(steps), str):
        defects.append("python-version")

    if _find_step(steps, "run", "python -m pytest") is None:
        defects.append("tests-absents")

    # « in » marche pour les trois écritures : texte, liste ou dictionnaire.
    # Dans un dictionnaire, il cherche la clé, même si sa valeur est None.
    events = workflow["on"]
    if "push" not in events:
        defects.append("push-absent")
    if "pull_request" not in events:
        defects.append("pull-request-absent")

    return defects


def find_dependabot_defects(path: Path, ecosystems: list[str]) -> list[str]:
    """Renvoie les codes des défauts d'un dependabot.yml, dans l'ordre de l'énoncé.

    `ecosystems` liste les familles de dépendances que le fichier doit surveiller.
    """
    config = read_yaml(path)
    updates = config.get("updates", [])
    defects = []

    if config.get("version") != 2:
        defects.append("version")

    watched = [update["package-ecosystem"] for update in updates]
    for ecosystem in ecosystems:
        if ecosystem not in watched:
            defects.append(f"manque:{ecosystem}")

    for update in updates:
        if "interval" not in update.get("schedule", {}):
            defects.append(f"intervalle:{update['package-ecosystem']}")

    return defects
