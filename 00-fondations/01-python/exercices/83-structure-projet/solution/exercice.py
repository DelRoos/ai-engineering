"""Création et audit de la structure standard d'un projet Python."""

from __future__ import annotations

from pathlib import Path


def normalize_package_name(project_name: str) -> str:
    """Convertit un nom de projet en nom de paquet Python valide."""
    cleaned = project_name.strip().lower().replace("-", "_").replace(" ", "_")
    if not cleaned:
        raise ValueError("Le nom du projet ne peut pas être vide.")
    if not cleaned[0].isalpha():
        raise ValueError("Le nom du paquet doit commencer par une lettre.")
    if not all(ch.isalnum() or ch == "_" for ch in cleaned):
        raise ValueError(
            "Le nom du paquet ne peut contenir que des lettres, chiffres et '_'."
        )
    return cleaned


def scaffold_project(root: Path, project_name: str) -> list[Path]:
    """Crée l'arborescence standard (src, tests, docs, README, requirements, .gitignore)."""
    package_name = normalize_package_name(project_name)
    display_name = project_name.strip()

    (root / "src" / package_name).mkdir(parents=True, exist_ok=True)
    (root / "tests").mkdir(parents=True, exist_ok=True)
    (root / "docs").mkdir(parents=True, exist_ok=True)

    files_content: dict[Path, str] = {
        root / "src" / package_name / "__init__.py": f'"""Paquet {package_name}."""\n',
        root / "src" / package_name / "main.py": (
            f'"""Point d\'entrée de {package_name}."""\n\n\n'
            "def run() -> str:\n"
            '    """Exécute le traitement principal."""\n'
            f'    return "{package_name}"\n'
        ),
        root / "tests" / "__init__.py": "",
        root / "tests" / "test_main.py": (
            '"""Tests initiaux du projet."""\n\n\n'
            "def test_ok() -> None:\n"
            "    assert True\n"
        ),
        root / "docs" / "guide.md": f"# Guide de {display_name}\n",
        root / "README.md": f"# {display_name}\n",
        root / "requirements.txt": "pytest>=8.0.0\nruff>=0.6.0\n",
        root / ".gitignore": ".venv/\n__pycache__/\n*.pyc\n",
    }

    for path, content in files_content.items():
        path.write_text(content, encoding="utf-8")

    return sorted(files_content)


def audit_project_structure(root: Path) -> dict[str, object]:
    """Vérifie la présence des dossiers et fichiers attendus dans un projet Python."""
    checks = {
        ".gitignore": (root / ".gitignore").is_file(),
        "README.md": (root / "README.md").is_file(),
        "requirements.txt": (root / "requirements.txt").is_file(),
        "src": (root / "src").is_dir(),
        "tests": (root / "tests").is_dir(),
    }
    missing = sorted(name for name, present in checks.items() if not present)
    return {
        "has_src": checks["src"],
        "has_tests": checks["tests"],
        "has_readme": checks["README.md"],
        "has_requirements": checks["requirements.txt"],
        "has_gitignore": checks[".gitignore"],
        "missing": missing,
    }
