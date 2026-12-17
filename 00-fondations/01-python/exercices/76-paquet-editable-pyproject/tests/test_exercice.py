"""Tests de l'exercice « Préparer un paquet local installable (pyproject.toml) »."""

import tomllib
from pathlib import Path

import pytest
from exercice import (
    normalize_package_name,
    read_pyproject,
    scaffold_editable_package,
    validate_src_layout,
)


def test_normalize_package_name():
    with pytest.raises(ValueError):
        normalize_package_name("")
    with pytest.raises(ValueError):
        normalize_package_name("   ")

    assert normalize_package_name("  Moringa-Pay.CLI  ") == "moringa_pay_cli", (
        "normalize_package_name doit mettre en minuscules et remplacer '-' et '.' par '_'."
    )


def test_read_pyproject_et_erreurs(tmp_path: Path):
    with pytest.raises(FileNotFoundError, match="introuvable"):
        read_pyproject(tmp_path)

    pyproject = tmp_path / "pyproject.toml"
    pyproject.write_text("[tool.ruff]\nline-length = 88\n", encoding="utf-8")
    with pytest.raises(ValueError):
        read_pyproject(tmp_path)

    pyproject.write_text('project = "invalide"\n', encoding="utf-8")
    with pytest.raises(ValueError):
        read_pyproject(tmp_path)

    pyproject.write_text('[project]\nname = "   "\nversion = "1.0.0"\n', encoding="utf-8")
    with pytest.raises(ValueError, match="project.name"):
        read_pyproject(tmp_path)

    pyproject.write_text('[project]\nname = "koura"\nversion = ""\n', encoding="utf-8")
    with pytest.raises(ValueError):
        read_pyproject(tmp_path)

    pyproject.write_text(
        '[project]\nname = "koura"\nversion = "1.0.0"\ndependencies = "requests"\n',
        encoding="utf-8",
    )
    with pytest.raises(ValueError):
        read_pyproject(tmp_path)

    pyproject.write_text(
        '[project]\nname = "  Koura-CLI  "\nversion = " 0.4.2 "\ndependencies = ["httpx>=0.27"]\n',
        encoding="utf-8",
    )
    info = read_pyproject(tmp_path)
    assert info == {
        "name": "Koura-CLI",
        "version": "0.4.2",
        "package_dir": "koura_cli",
        "dependencies": ["httpx>=0.27"],
    }, f"Métadonnées lues inattendues : {info!r}."


def test_validate_src_layout_et_pycache(tmp_path: Path):
    (tmp_path / "pyproject.toml").write_text(
        '[project]\nname = "benin-meteo"\nversion = "0.2.0"\n',
        encoding="utf-8",
    )
    with pytest.raises(FileNotFoundError):
        validate_src_layout(tmp_path)

    pkg_dir = tmp_path / "src" / "benin_meteo"
    pkg_dir.mkdir(parents=True)
    (pkg_dir / "__init__.py").write_text('__version__ = "0.2.0"\n', encoding="utf-8")
    (pkg_dir / "station.py").write_text("TEMP_MIN = 15\n", encoding="utf-8")
    pycache = pkg_dir / "__pycache__"
    pycache.mkdir()
    (pycache / "station.cpython-313.py").write_text("# cache\n", encoding="utf-8")

    result = validate_src_layout(tmp_path)
    assert result == {
        "name": "benin-meteo",
        "version": "0.2.0",
        "package_dir": "benin_meteo",
        "module_count": 2,
        "editable_command": "pip install -e .",
    }, f"Résultat de validation inattendu : {result!r}."


def test_scaffold_editable_package(tmp_path: Path):
    with pytest.raises(ValueError):
        scaffold_editable_package(tmp_path, "   ")
    with pytest.raises(ValueError):
        scaffold_editable_package(tmp_path, "togo-agro", version="  ")

    dest = tmp_path / "sous_dossier" / "projet_togo"
    toml_path = scaffold_editable_package(dest, "  Togo-Agro  ", version=" 1.2.0 ")
    assert toml_path == dest / "pyproject.toml", (
        f"Chemin retourné attendu {dest / 'pyproject.toml'}, obtenu {toml_path}."
    )
    assert (dest / "tests").is_dir(), "Le dossier tests/ doit être créé."

    with toml_path.open("rb") as fh:
        parsed = tomllib.load(fh)
    assert parsed["build-system"]["build-backend"] == "setuptools.build_meta", (
        "Le backend setuptools doit être déclaré dans [build-system]."
    )
    assert parsed["project"]["requires-python"] == ">=3.11", (
        "requires-python doit valoir '>=3.11'."
    )

    init_text = (dest / "src" / "togo_agro" / "__init__.py").read_text(encoding="utf-8")
    assert '__version__ = "1.2.0"' in init_text, (
        "__init__.py doit définir __version__ avec la version fournie."
    )

    summary = validate_src_layout(dest)
    assert summary == {
        "name": "Togo-Agro",
        "version": "1.2.0",
        "package_dir": "togo_agro",
        "module_count": 1,
        "editable_command": "pip install -e .",
    }, f"Le squelette généré doit passer validate_src_layout : {summary!r}."

    # Un second appel sur le même dossier existant doit réussir (exist_ok=True)
    toml_path_again = scaffold_editable_package(dest, "Togo-Agro", version="1.2.1")
    assert toml_path_again == toml_path, (
        "scaffold_editable_package doit être idempotent sur un dossier déjà existant."
    )
