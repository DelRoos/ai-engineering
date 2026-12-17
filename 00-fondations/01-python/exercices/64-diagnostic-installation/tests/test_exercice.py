"""Tests de l'exercice « Programmer le diagnostic d'installation de 0.0 »."""

from pathlib import Path

import pytest
from exercice import (
    check_python_version,
    find_missing_files,
    find_missing_tools,
    run_diagnostic,
)


def test_check_python_version_valide_et_erreurs():
    exact = check_python_version((3, 11))
    assert exact is True, (
        f"Python 3.11 atteint la borne minimale 3.11 et doit renvoyer True, obtenu {exact!r}."
    )

    sup = check_python_version((3, 13, 2))
    assert sup is True, (
        f"Python 3.13.2 est supérieur à 3.11 et doit renvoyer True, obtenu {sup!r}."
    )

    trop_ancien = check_python_version((3, 10, 9))
    assert trop_ancien is False, (
        f"Version 3.10.9 trop ancienne : doit renvoyer False, obtenu {trop_ancien!r}."
    )

    trop_ancien_majeur = check_python_version((2, 12, 0))
    assert trop_ancien_majeur is False, (
        f"Version 2.12.0 trop ancienne : doit renvoyer False, obtenu {trop_ancien_majeur!r}."
    )

    personnalise = check_python_version((3, 11, 8), minimum=(3, 12))
    assert personnalise is False, (
        f"Avec minimum=(3, 12), 3.11.8 doit renvoyer False, obtenu {personnalise!r}."
    )
    assert check_python_version((3, 0, 1), minimum=(3, 0)) is True, (
        "Avec minimum=(3, 0), 3.0.1 doit renvoyer True."
    )

    with pytest.raises(ValueError):
        check_python_version((3,))
    with pytest.raises(ValueError):
        check_python_version((3, 11, 0), minimum=(3,))  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        check_python_version((-3, 11, 0))
    with pytest.raises(ValueError):
        check_python_version((3, "11"))
    with pytest.raises(ValueError):
        check_python_version((3, 11), minimum=(True, 11))
    with pytest.raises(ValueError):
        check_python_version((3, 11, 0), minimum=(3, -1))


def test_find_missing_files_et_dossier_invalide(tmp_path: Path):
    (tmp_path / "README.md").write_text("# Formation\n", encoding="utf-8")
    (tmp_path / "outils").mkdir()
    (tmp_path / "outils" / "check.py").write_text("print('ok')\n", encoding="utf-8")
    (tmp_path / "outils" / "dossier_piege").mkdir()

    attendus = [
        "README.md",
        "outils/check.py",
        "outils/requirements.txt",
        "outils/dossier_piege",
    ]
    manquants = find_missing_files(tmp_path, attendus)
    assert manquants == ["outils/requirements.txt", "outils/dossier_piege"], (
        "Un fichier absent et un dossier portant le nom d'un fichier attendu doivent être "
        f"signalés comme manquants, obtenu {manquants!r}."
    )

    assert find_missing_files(tmp_path, ["README.md", "outils/check.py"]) == [], (
        "Quand tous les fichiers existent, find_missing_files doit renvoyer []."
    )
    assert find_missing_files(tmp_path, []) == [], (
        "Sans fichier attendu, find_missing_files doit renvoyer []."
    )

    with pytest.raises(FileNotFoundError):
        find_missing_files(tmp_path / "absent", ["README.md"])

    fichier_seul = tmp_path / "README.md"
    with pytest.raises(FileNotFoundError):
        find_missing_files(fichier_seul, ["README.md"])


def test_find_missing_tools_avec_injection_et_validation():
    presents = {"git", "pytest"}

    def fake_which(name: str) -> str | None:
        return f"/usr/bin/{name}" if name in presents else None

    manquants = find_missing_tools([" git ", "ruff", "pytest", "uv"], which_fn=fake_which)
    assert manquants == ["ruff", "uv"], (
        f"Outils manquants attendus ['ruff', 'uv'], obtenu {manquants!r}."
    )

    assert find_missing_tools(["git", "pytest"], which_fn=fake_which) == [], (
        "Quand tous les outils sont trouvés, find_missing_tools doit renvoyer []."
    )

    with pytest.raises(ValueError):
        find_missing_tools(["git", "   "], which_fn=fake_which)


def test_run_diagnostic_conforme_et_non_conforme(tmp_path: Path):
    projet = tmp_path / "depot"
    projet.mkdir()
    (projet / "README.md").write_text("# Dépôt\n", encoding="utf-8")
    (projet / "outils").mkdir()
    (projet / "outils" / "check.py").write_text("", encoding="utf-8")

    rapport_ok = tmp_path / "logs" / "rapports" / "ok.txt"
    erreurs_ok = run_diagnostic(
        root=projet,
        report_path=rapport_ok,
        version_info=(3, 12, 4),
        required_files=["README.md", "outils/check.py"],
        required_tools=["git", "pytest"],
        which_fn=lambda name: f"/usr/bin/{name}",
    )
    assert erreurs_ok == [], (
        f"Une installation complète ne doit signaler aucune erreur, obtenu {erreurs_ok!r}."
    )
    assert rapport_ok.is_file(), "Le fichier rapport doit être créé même dans un nouveau sous-dossier."
    contenu_ok = rapport_ok.read_text(encoding="utf-8")
    assert contenu_ok == "OK : installation conforme.\n", (
        f"Rapport conforme inattendu : {contenu_ok!r}."
    )

    rapport_ko = tmp_path / "logs" / "rapports" / "ko.txt"
    erreurs_ko = run_diagnostic(
        root=projet,
        report_path=rapport_ko,
        version_info=(3, 9, 7),
        required_files=["README.md", "outils/requirements.txt"],
        required_tools=["git", "ruff"],
        which_fn=lambda name: "/usr/bin/git" if name == "git" else None,
    )
    attendu_ko = [
        "Python 3.11 ou plus requis (trouvé 3.9).",
        "Fichier manquant : outils/requirements.txt",
        "Outil manquant : ruff",
    ]
    assert erreurs_ko == attendu_ko, (
        f"Liste d'erreurs attendue {attendu_ko!r}, obtenue {erreurs_ko!r}."
    )
    contenu_ko = rapport_ko.read_text(encoding="utf-8")
    assert contenu_ko == (
        "PROBLÈMES DÉTECTÉS :\n"
        "- Python 3.11 ou plus requis (trouvé 3.9).\n"
        "- Fichier manquant : outils/requirements.txt\n"
        "- Outil manquant : ruff\n"
    ), f"Contenu du rapport non conforme inattendu : {contenu_ko!r}."
