"""Validation et préparation d'un paquet Python installable en mode développement."""

from __future__ import annotations

from pathlib import Path


def normalize_package_name(project_name: str) -> str:
    """Convertit un nom de projet (ex. 'Agri-Tools') en nom de paquet Python."""
    raise NotImplementedError("À toi de jouer : normalise le nom du paquet.")


def read_pyproject(project_dir: Path | str) -> dict[str, object]:
    """Lit et valide les métadonnées minimales d'un fichier pyproject.toml."""
    raise NotImplementedError("À toi de jouer : lis pyproject.toml avec tomllib.")


def validate_src_layout(project_dir: Path | str) -> dict[str, object]:
    """Vérifie qu'un projet respecte l'arborescence src/ pour pip install -e ."""
    raise NotImplementedError("À toi de jouer : vérifie src/<package_dir>/__init__.py.")


def scaffold_editable_package(
    target_dir: Path | str, project_name: str, version: str = "0.1.0"
) -> Path:
    """Crée une arborescence src/ complète avec pyproject.toml prête pour pip install -e ."""
    raise NotImplementedError("À toi de jouer : génère pyproject.toml et src/<paquet>/.")
