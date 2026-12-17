"""Validation et préparation d'un paquet Python installable en mode développement."""

from __future__ import annotations

import tomllib
from pathlib import Path


def normalize_package_name(project_name: str) -> str:
    """Convertit un nom de projet (ex. 'Agri-Tools') en nom de paquet Python."""
    cleaned = project_name.strip()
    if not cleaned:
        raise ValueError("Le nom du projet ne peut pas être vide.")
    return cleaned.lower().replace("-", "_").replace(".", "_")


def read_pyproject(project_dir: Path | str) -> dict[str, object]:
    """Lit et valide les métadonnées minimales d'un fichier pyproject.toml."""
    pyproject_path = Path(project_dir) / "pyproject.toml"
    if not pyproject_path.is_file():
        raise FileNotFoundError(f"Fichier introuvable : {pyproject_path}")

    with pyproject_path.open("rb") as fh:
        data = tomllib.load(fh)

    project = data.get("project")
    if not project or not isinstance(project, dict):
        raise ValueError("La section [project] est absente de pyproject.toml.")

    name = project.get("name")
    version = project.get("version")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Le champ project.name doit être une chaîne non vide.")
    if not isinstance(version, str) or not version.strip():
        raise ValueError("Le champ project.version doit être une chaîne non vide.")

    dependencies = project.get("dependencies", [])
    if dependencies is None or not isinstance(dependencies, list):
        raise ValueError("Le champ project.dependencies doit être une liste.")

    return {
        "name": name.strip(),
        "version": version.strip(),
        "package_dir": normalize_package_name(name),
        "dependencies": list(dependencies),
    }


def validate_src_layout(project_dir: Path | str) -> dict[str, object]:
    """Vérifie qu'un projet respecte l'arborescence src/ pour pip install -e ."""
    root = Path(project_dir)
    info = read_pyproject(root)
    package_dir = str(info["package_dir"])
    pkg_path = root / "src" / package_dir
    init_file = pkg_path / "__init__.py"
    if not init_file.is_file():
        raise FileNotFoundError(f"Fichier __init__.py manquant : {init_file}")

    py_files = [
        p for p in pkg_path.rglob("*.py") if "__pycache__" not in p.parts
    ]
    return {
        "name": info["name"],
        "version": info["version"],
        "package_dir": package_dir,
        "module_count": len(py_files),
        "editable_command": "pip install -e .",
    }


def scaffold_editable_package(
    target_dir: Path | str, project_name: str, version: str = "0.1.0"
) -> Path:
    """Crée une arborescence src/ complète avec pyproject.toml prête pour pip install -e ."""
    cleaned_version = version.strip()
    if not cleaned_version:
        raise ValueError("La version ne peut pas être vide.")

    root = Path(target_dir)
    package_dir = normalize_package_name(project_name)
    cleaned_name = project_name.strip()
    pkg_path = root / "src" / package_dir
    pkg_path.mkdir(parents=True, exist_ok=True)
    (root / "tests").mkdir(exist_ok=True)

    (pkg_path / "__init__.py").write_text(
        f'"""Paquet {cleaned_name}."""\n\n__version__ = "{cleaned_version}"\n',
        encoding="utf-8",
    )

    pyproject_content = (
        "[build-system]\n"
        'requires = ["setuptools>=61.0"]\n'
        'build-backend = "setuptools.build_meta"\n\n'
        "[project]\n"
        f'name = "{cleaned_name}"\n'
        f'version = "{cleaned_version}"\n'
        'requires-python = ">=3.11"\n'
        "dependencies = []\n"
    )
    pyproject_path = root / "pyproject.toml"
    pyproject_path.write_text(pyproject_content, encoding="utf-8")
    return pyproject_path
