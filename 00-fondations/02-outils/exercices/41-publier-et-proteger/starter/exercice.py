"""Exercice : publier un site et protéger les secrets de ses workflows.

Complète les trois fonctions du bas, puis lance les tests depuis la racine du dépôt :
    python outils/check.py 00-fondations/02-outils/exercices/41-publier-et-proteger
"""

from __future__ import annotations

import yaml

# Les noms de page d'entrée que GitHub Pages cherche (leçon « GitHub Pages »).
ENTRY_PAGES = ["index.html", "index.md", "README.md"]

# Une variable est sensible si son nom contient un de ces mots.
SENSITIVE_WORDS = ["KEY", "TOKEN", "PASSWORD", "SECRET"]


def load_workflow(text: str) -> dict:
    """Lit le texte YAML d'un workflow et renvoie un dictionnaire (fonction fournie)."""
    workflow = yaml.safe_load(text)
    # PyYAML lit la clé « on » comme le booléen True : on lui rend son nom.
    if True in workflow:
        workflow["on"] = workflow.pop(True)
    return workflow


def build_pages_url(account: str, repository: str) -> str:
    """Renvoie l'adresse du site GitHub Pages d'un dépôt."""
    raise NotImplementedError(
        "À toi de jouer : construis l'adresse du site, sans oublier le cas spécial "
        "du dépôt « <compte>.github.io »."
    )


def has_entry_page(files: list[str], source: str) -> bool:
    """Dit si le dossier source a une page d'entrée à son premier niveau."""
    raise NotImplementedError(
        "À toi de jouer : cherche une page de ENTRY_PAGES au premier niveau du "
        "dossier source."
    )


def find_plain_secrets(workflow_text: str) -> list[tuple[str, str, str]]:
    """Renvoie (job, step, variable) pour chaque valeur sensible écrite en clair."""
    raise NotImplementedError(
        "À toi de jouer : lis le workflow avec load_workflow, puis parcours les jobs, "
        "les steps et leurs variables « env »."
    )
