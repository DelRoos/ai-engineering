"""Création et audit de la structure standard d'un projet Python."""

from __future__ import annotations

from pathlib import Path


def normalize_package_name(project_name: str) -> str:
    """Convertit un nom de projet en nom de paquet Python valide."""
    raise NotImplementedError(
        "À toi de jouer : nettoie le nom et vérifie qu'il commence par une lettre."
    )


def scaffold_project(root: Path, project_name: str) -> list[Path]:
    """Crée l'arborescence standard (src, tests, docs, README, requirements, .gitignore)."""
    raise NotImplementedError(
        "À toi de jouer : crée les dossiers et les fichiers du projet dans root."
    )


def audit_project_structure(root: Path) -> dict[str, object]:
    """Vérifie la présence des dossiers et fichiers attendus dans un projet Python."""
    raise NotImplementedError(
        "À toi de jouer : vérifie src, tests, README.md, requirements.txt et .gitignore."
    )
