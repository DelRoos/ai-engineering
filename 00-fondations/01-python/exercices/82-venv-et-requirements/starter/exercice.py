"""Inspection hors ligne d'un environnement virtuel et d'un fichier requirements.txt."""

from __future__ import annotations

from pathlib import Path


def venv_python_path(venv_dir: Path, platform: str) -> Path:
    """Renvoie le chemin attendu de l'exécutable Python dans un venv."""
    raise NotImplementedError(
        "À toi de jouer : renvoie Scripts/python.exe sous Windows et bin/python sinon."
    )


def is_valid_venv(venv_dir: Path) -> bool:
    """Vérifie qu'un dossier contient pyvenv.cfg et un exécutable Python."""
    raise NotImplementedError(
        "À toi de jouer : vérifie la présence de pyvenv.cfg et de l'exécutable Python."
    )


def parse_requirements(text: str) -> list[tuple[str, str]]:
    """Extrait les couples (paquet, spécification) depuis le contenu d'un requirements.txt."""
    raise NotImplementedError(
        "À toi de jouer : ignore les commentaires et extrais (nom, spec) par ligne."
    )


def find_unpinned_packages(text: str) -> list[str]:
    """Renvoie la liste triée des paquets qui ne sont pas épinglés avec ==."""
    raise NotImplementedError(
        "À toi de jouer : filtre les paquets dont la spécification ne commence pas par ==."
    )
