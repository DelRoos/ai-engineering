"""Inspection hors ligne d'un environnement virtuel et d'un fichier requirements.txt."""

from __future__ import annotations

import re
from pathlib import Path

_REQ_PATTERN = re.compile(r"^([A-Za-z0-9._-]+)\s*((?:==|>=|<=|~=|!=|>|<).*)?$")


def venv_python_path(venv_dir: Path, platform: str) -> Path:
    """Renvoie le chemin attendu de l'exécutable Python dans un venv."""
    cleaned_platform = platform.strip().lower()
    if not cleaned_platform:
        raise ValueError("Le nom de plateforme ne peut pas être vide.")
    if cleaned_platform.startswith("win"):
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"


def is_valid_venv(venv_dir: Path) -> bool:
    """Vérifie qu'un dossier contient pyvenv.cfg et un exécutable Python."""
    if not venv_dir.is_dir():
        return False
    if not (venv_dir / "pyvenv.cfg").is_file():
        return False
    has_unix_python = (venv_dir / "bin" / "python").is_file()
    has_win_python = (venv_dir / "Scripts" / "python.exe").is_file()
    return has_unix_python or has_win_python


def parse_requirements(text: str) -> list[tuple[str, str]]:
    """Extrait les couples (paquet, spécification) depuis le contenu d'un requirements.txt."""
    results: list[tuple[str, str]] = []
    for raw_line in text.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        match = _REQ_PATTERN.fullmatch(line)
        if match is None:
            raise ValueError(f"Ligne de dépendance invalide : {line!r}")
        package_name = match.group(1).lower()
        spec = (match.group(2) or "").replace(" ", "")
        results.append((package_name, spec))
    return results


def find_unpinned_packages(text: str) -> list[str]:
    """Renvoie la liste triée des paquets qui ne sont pas épinglés avec ==."""
    return sorted(
        package_name
        for package_name, spec in parse_requirements(text)
        if not spec.startswith("==")
    )
