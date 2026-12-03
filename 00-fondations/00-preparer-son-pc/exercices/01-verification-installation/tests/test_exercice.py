"""Tests automatiques pour l'exercice clé 0.0-ex01."""

import importlib.util
import shutil
import sys
from pathlib import Path

import pytest
from exercice import (
    extract_error_type,
    has_repo_files,
    is_python_ready,
    missing_tools,
)


def test_is_python_ready_accepts_3_11_and_above() -> None:
    """Vérifie le seuil exact 3.11 et les versions plus récentes."""
    assert is_python_ready((3, 11)) is True, (
        "Attendu True pour Python 3.11 (seuil exact), obtenu False. "
        "Piste : utilise >= et non >."
    )
    assert is_python_ready((3, 14)) is True, (
        "Attendu True pour Python 3.14, obtenu False."
    )
    assert is_python_ready((4, 0)) is True, (
        "Attendu True pour Python 4.0, obtenu False. "
        "Piste : compare le tuple entier version_info >= (3, 11)."
    )


def test_is_python_ready_rejects_older_versions() -> None:
    """Refuse les versions inférieures à Python 3.11."""
    assert is_python_ready((3, 10)) is False, (
        "Attendu False pour Python 3.10 (trop ancien), obtenu True."
    )
    assert is_python_ready((2, 7)) is False, (
        "Attendu False pour Python 2.7, obtenu True."
    )


def test_missing_tools_returns_sorted_missing_list() -> None:
    """Détecte les outils absents et les trie par ordre alphabétique."""
    required = ["ruff", "git", "pytest", "python"]
    available = {"git", "python"}
    result = missing_tools(required, available)
    assert result == ["pytest", "ruff"], (
        f"Attendu ['pytest', 'ruff'], obtenu {result!r}. "
        "Piste : garde les outils absents de available_tools et trie la liste."
    )


def test_missing_tools_empty_when_all_present() -> None:
    """Renvoie une liste vide quand tous les outils requis sont présents."""
    result = missing_tools(["git", "pytest"], {"git", "pytest", "ruff"})
    assert result == [], (
        f"Attendu [] quand tous les outils sont présents, obtenu {result!r}."
    )


def test_has_repo_files_true_and_false(tmp_path: Path) -> None:
    """Vérifie la présence de fichiers imbriqués dans un dossier temporaire."""
    (tmp_path / "outils").mkdir()
    (tmp_path / "AGENTS.md").write_text("ok", encoding="utf-8")
    (tmp_path / "outils" / "check.py").write_text("ok", encoding="utf-8")

    assert has_repo_files(tmp_path, ["AGENTS.md", "outils/check.py"]) is True, (
        "Attendu True quand tous les fichiers attendus existent dans repo_root."
    )
    assert (
        has_repo_files(tmp_path, ["AGENTS.md", "outils/absent.py"]) is False
    ), (
        "Attendu False quand un des fichiers attendus n'existe pas. "
        "Piste : renvoie False dès qu'un fichier manque."
    )


def test_extract_error_type_reads_last_non_empty_line() -> None:
    """Extrait le type d'erreur en bas du traceback, même avec lignes vides."""
    tb = (
        "Traceback (most recent call last):\n"
        '  File "ventes.py", line 9, in <module>\n'
        "    calculer(10, 0)\n"
        "ZeroDivisionError: division by zero\n\n"
    )
    result = extract_error_type(tb)
    assert result == "ZeroDivisionError", (
        f"Attendu 'ZeroDivisionError', obtenu {result!r}. "
        "Piste : prends la dernière ligne non vide et coupe avant ':'."
    )


def test_extract_error_type_without_colon_and_empty() -> None:
    """Gère une exception sans message après ':' et lève ValueError si vide."""
    result = extract_error_type("Traceback (most recent call last):\n  KeyError  \n")
    assert result == "KeyError", (
        f"Attendu 'KeyError' sans espaces, obtenu {result!r}."
    )
    with pytest.raises(ValueError):
        extract_error_type("   \n\n  ")


def test_real_pc_environment_is_ready() -> None:
    """Contrôle réel de l'environnement de travail de l'apprenant."""
    current_version = (sys.version_info.major, sys.version_info.minor)
    assert is_python_ready(current_version) is True, (
        f"Ton Python actuel ({current_version[0]}.{current_version[1]}) "
        "est inférieur à 3.11. Installe Python 3.11 ou plus."
    )
    assert shutil.which("git") is not None, (
        "La commande 'git' est introuvable dans ton terminal. "
        "Vérifie l'installation de Git (chapitre 3)."
    )
    for pkg in ("pytest", "yaml"):
        assert importlib.util.find_spec(pkg) is not None, (
            f"Le package '{pkg}' manque dans ton environnement Python. "
            "Active .venv puis lance pip install -r outils/requirements.txt."
        )
    repo_root = Path(__file__).resolve().parents[5]
    assert has_repo_files(repo_root, ["AGENTS.md", "outils/check.py"]) is True, (
        "Les fichiers de la formation (AGENTS.md, outils/check.py) sont "
        "introuvables à la racine du dépôt."
    )
