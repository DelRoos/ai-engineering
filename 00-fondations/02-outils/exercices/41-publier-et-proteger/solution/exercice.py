"""Solution de référence : publier un site et protéger les secrets de ses workflows."""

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
    if not account or not repository:
        raise ValueError("Il faut un nom de compte et un nom de dépôt.")
    host = f"{account.lower()}.github.io"
    # Cas spécial : ce dépôt donne le site du compte, sans nom de dépôt.
    if repository == host:
        return f"https://{host}"
    return f"https://{host}/{repository}/"


def has_entry_page(files: list[str], source: str) -> bool:
    """Dit si le dossier source a une page d'entrée à son premier niveau."""
    if source not in ("/", "/docs"):
        raise ValueError(f"La source doit être « / » ou « /docs », pas {source!r}.")
    folder = "" if source == "/" else "docs/"
    # On compare des chemins entiers : une page d'un sous-dossier ne compte pas.
    return any(folder + page in files for page in ENTRY_PAGES)


def _is_sensitive(name: str) -> bool:
    """Dit si un des mots du nom, séparés par « _ », est un mot sensible."""
    return any(word in SENSITIVE_WORDS for word in name.upper().split("_"))


def _reads_secret(value: str) -> bool:
    """Dit si la valeur entière est une lecture de secret, avec ou sans espaces."""
    compact = value.replace(" ", "")
    return compact.startswith("${{secrets.") and compact.endswith("}}")


def find_plain_secrets(workflow_text: str) -> list[tuple[str, str, str]]:
    """Renvoie (job, step, variable) pour chaque valeur sensible écrite en clair."""
    workflow = load_workflow(workflow_text)
    found = []
    for job_name, job in workflow["jobs"].items():
        for number, step in enumerate(job.get("steps", []), start=1):
            # « env: » écrit sans rien dessous vaut None : on le lit comme vide.
            variables = step.get("env") or {}
            for name, value in variables.items():
                text = "" if value is None else str(value)
                if _is_sensitive(name) and text and not _reads_secret(text):
                    # La valeur n'est jamais renvoyée : elle finirait à l'écran.
                    found.append((job_name, step.get("name", f"step {number}"), name))
    return found
