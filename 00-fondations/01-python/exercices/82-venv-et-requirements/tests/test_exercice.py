"""Tests de l'exercice « Environnement virtuel et requirements.txt »."""

from pathlib import Path

import pytest
from exercice import (
    find_unpinned_packages,
    is_valid_venv,
    parse_requirements,
    venv_python_path,
)


def test_venv_python_path():
    base = Path("pharmacie_abidjan/.venv")
    assert venv_python_path(base, "win32") == base / "Scripts" / "python.exe", (
        "Sous Windows ('win32'), l'exécutable doit être dans Scripts/python.exe."
    )
    assert venv_python_path(base, "  WIN64 ") == base / "Scripts" / "python.exe", (
        "Le nom de plateforme doit être nettoyé et comparé sans tenir compte de la casse."
    )
    assert venv_python_path(base, "linux") == base / "bin" / "python", (
        "Sous Linux, l'exécutable doit être dans bin/python."
    )
    assert venv_python_path(base, "darwin") == base / "bin" / "python", (
        "Sous macOS ('darwin'), l'exécutable doit être dans bin/python."
    )
    with pytest.raises(ValueError):
        venv_python_path(base, "   ")


def test_is_valid_venv(tmp_path: Path):
    assert is_valid_venv(tmp_path / "absent") is False, (
        "Un dossier inexistant ne peut pas être un venv valide."
    )

    fichier = tmp_path / "pas_un_dossier"
    fichier.write_text("test", encoding="utf-8")
    assert is_valid_venv(fichier) is False, (
        "Un simple fichier ne doit pas être reconnu comme un venv."
    )

    sans_cfg = tmp_path / "sans_cfg"
    (sans_cfg / "bin").mkdir(parents=True)
    (sans_cfg / "bin" / "python").write_text("", encoding="utf-8")
    assert is_valid_venv(sans_cfg) is False, (
        "Un dossier sans pyvenv.cfg ne doit pas être accepté."
    )

    sans_python = tmp_path / "sans_python"
    sans_python.mkdir()
    (sans_python / "pyvenv.cfg").write_text("home = /usr/bin\n", encoding="utf-8")
    assert is_valid_venv(sans_python) is False, (
        "Un venv sans exécutable Python ne doit pas être accepté."
    )

    venv_linux = tmp_path / "venv_linux"
    (venv_linux / "bin").mkdir(parents=True)
    (venv_linux / "pyvenv.cfg").write_text("home = /usr/bin\n", encoding="utf-8")
    (venv_linux / "bin" / "python").write_text("", encoding="utf-8")
    assert is_valid_venv(venv_linux) is True, (
        "Un venv Linux avec pyvenv.cfg et bin/python doit être valide."
    )

    venv_win = tmp_path / "venv_win"
    (venv_win / "Scripts").mkdir(parents=True)
    (venv_win / "pyvenv.cfg").write_text("home = C:\\Python\n", encoding="utf-8")
    (venv_win / "Scripts" / "python.exe").write_text("", encoding="utf-8")
    assert is_valid_venv(venv_win) is True, (
        "Un venv Windows avec pyvenv.cfg et Scripts/python.exe doit être valide."
    )


def test_parse_requirements_et_erreurs():
    contenu = (
        "# Dépendances du projet d'inventaire\n"
        "\n"
        "Requests == 2.32.3  # client HTTP\n"
        "pytest>=8.0.0\n"
        "ruff\n"
        "pandas~=2.2.0\n"
    )
    parsed = parse_requirements(contenu)
    assert parsed == [
        ("requests", "==2.32.3"),
        ("pytest", ">=8.0.0"),
        ("ruff", ""),
        ("pandas", "~=2.2.0"),
    ], f"Analyse de requirements.txt inattendue : {parsed!r}."

    assert parse_requirements("   \n# uniquement des commentaires\n") == [], (
        "Un fichier sans dépendances doit renvoyer une liste vide."
    )

    with pytest.raises(ValueError):
        parse_requirements("paquet invalide ===")


def test_find_unpinned_packages():
    contenu = (
        "ruff==0.6.0\n"
        "pytest>=8.0.0\n"
        "httpx\n"
        "Pillow==10.4.0\n"
        "click~=8.1.7\n"
    )
    unpinned = find_unpinned_packages(contenu)
    assert unpinned == ["click", "httpx", "pytest"], (
        f"Paquets non épinglés attendus ['click', 'httpx', 'pytest'], obtenu {unpinned!r}."
    )
