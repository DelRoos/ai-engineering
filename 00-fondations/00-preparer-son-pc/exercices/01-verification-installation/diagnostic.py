"""Vérification locale de l’installation, sans téléchargement ni modification."""

import importlib.util
import shutil
import sys
from pathlib import Path


def problems(root: Path):
    errors = []
    current_version = sys.version_info[:2]
    if current_version < (3, 11):
        errors.append("Python 3.11 ou plus est nécessaire. Reprends le chapitre 3.")
    if shutil.which("git") is None:
        errors.append("Git manque dans ce terminal. Reprends le chapitre 3.")
    for package in ("pytest", "yaml", "jsonschema", "ruff"):
        if importlib.util.find_spec(package) is None:
            errors.append(
                f"{package} manque. Active .venv et vérifie les paquets du chapitre 4."
            )
    for name in ("README.md", "outils/check.py", "outils/requirements.txt"):
        if not (root / name).is_file():
            errors.append(f"{name} manque. Vérifie le dépôt du chapitre 4.")
    return errors


if __name__ == "__main__":
    print("Version de Python", sys.version.split()[0])
    failures = problems(Path(__file__).resolve().parents[4])
    for failure in failures:
        print("-", failure)
    if not failures:
        print("Python, Git, paquets et fichiers détectés.")
    print("Vérifie aussi ton matériel et ouvre le dossier dans VS Code.")
    sys.exit(bool(failures))
