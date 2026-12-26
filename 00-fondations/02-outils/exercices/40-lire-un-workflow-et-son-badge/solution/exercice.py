"""Solution de référence : lire un workflow et construire son badge."""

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
    workflow = load_workflow(text)
    for key in ("on", "jobs"):
        # get() renvoie None si la clé manque ; une clé sans valeur vaut aussi None.
        if not workflow.get(key):
            raise ValueError(f"La clé « {key} » est absente ou vide.")

    events = workflow["on"]
    if isinstance(events, str):
        # Un seul event, écrit comme un texte : « on: push ».
        events = [events]

    jobs = {}
    actions = []
    for job_id, job in workflow["jobs"].items():
        jobs[job_id] = len(job["steps"])
        for step in job["steps"]:
            if "uses" not in step:
                continue
            # partition() coupe au premier « @ » ; sans « @ », version vaut "".
            name, _, version = step["uses"].partition("@")
            action = (name, version or None)
            if action not in actions:
                actions.append(action)

    # list() garde les éléments d'une liste, ou les clés d'un dictionnaire.
    return {"events": list(events), "jobs": jobs, "actions": actions}


def build_badge(
    account: str, repository: str, workflow_file: str, branch: str | None = None
) -> str:
    """Renvoie la ligne Markdown qui affiche le badge d'un workflow.

    Lève ValueError si workflow_file n'est pas un simple nom de fichier
    en « .yml » ou « .yaml ».
    """
    if "/" in workflow_file or not workflow_file.endswith((".yml", ".yaml")):
        raise ValueError(
            f"Donne le nom du fichier seul, en .yml ou .yaml, pas {workflow_file!r}."
        )
    url = (
        f"https://github.com/{account}/{repository}"
        f"/actions/workflows/{workflow_file}/badge.svg"
    )
    if branch is not None:
        url = f"{url}?branch={branch}"
    return f"![État de {workflow_file}]({url})"
