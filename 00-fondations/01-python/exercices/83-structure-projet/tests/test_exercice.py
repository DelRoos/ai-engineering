"""Tests de l'exercice « Structurer un projet Python »."""

from pathlib import Path

import pytest
from exercice import (
    audit_project_structure,
    normalize_package_name,
    scaffold_project,
)


def test_normalize_package_name():
    assert normalize_package_name("  Gestion-Cotonou ") == "gestion_cotonou", (
        "Les tirets doivent devenir '_' et les majuscules être mises en minuscules."
    )
    assert normalize_package_name("suivi stock 2") == "suivi_stock_2", (
        "Les espaces doivent être remplacés par '_' et les chiffres après la première lettre acceptés."
    )
    with pytest.raises(ValueError):
        normalize_package_name("   ")
    with pytest.raises(ValueError):
        normalize_package_name("2026_projet")
    with pytest.raises(ValueError):
        normalize_package_name("1abc")
    with pytest.raises(ValueError):
        normalize_package_name("projet@test")


def test_scaffold_project_cree_arborescence(tmp_path: Path):
    root = tmp_path / "client_benin" / "coop-porto-novo"
    created = scaffold_project(root, "Coop-Porto Novo")
    # Un deuxième appel sur un dossier existant ne doit pas échouer (exist_ok=True)
    created_bis = scaffold_project(root, "Coop-Porto Novo")
    assert created_bis == created, (
        "Réexécuter scaffold_project sur un dossier existant doit réussir."
    )

    expected = sorted(
        [
            root / ".gitignore",
            root / "README.md",
            root / "docs" / "guide.md",
            root / "requirements.txt",
            root / "src" / "coop_porto_novo" / "__init__.py",
            root / "src" / "coop_porto_novo" / "main.py",
            root / "tests" / "__init__.py",
            root / "tests" / "test_main.py",
        ]
    )
    assert created == expected, (
        f"Liste des fichiers créés inattendue : {created!r}."
    )
    for path in expected:
        assert path.is_file(), f"Le fichier attendu {path} n'existe pas sur disque."

    readme_text = (root / "README.md").read_text(encoding="utf-8")
    assert "Coop-Porto Novo" in readme_text, (
        "README.md doit contenir le nom du projet."
    )
    gitignore_text = (root / ".gitignore").read_text(encoding="utf-8")
    assert ".venv/" in gitignore_text and "__pycache__/" in gitignore_text, (
        ".gitignore doit ignorer .venv/ et __pycache__/."
    )
    main_text = (root / "src" / "coop_porto_novo" / "main.py").read_text(encoding="utf-8")
    assert "def run()" in main_text, (
        "main.py doit définir une fonction run()."
    )


def test_audit_project_structure(tmp_path: Path):
    empty_dir = tmp_path / "vide"
    empty_dir.mkdir()
    audit_vide = audit_project_structure(empty_dir)
    assert audit_vide == {
        "has_src": False,
        "has_tests": False,
        "has_readme": False,
        "has_requirements": False,
        "has_gitignore": False,
        "missing": [".gitignore", "README.md", "requirements.txt", "src", "tests"],
    }, f"Audit d'un dossier vide inattendu : {audit_vide!r}."

    # Un fichier nommé "src" n'est pas un dossier src/
    (empty_dir / "src").write_text("pas un dossier", encoding="utf-8")
    (empty_dir / "README.md").mkdir()  # Un dossier nommé README.md n'est pas un fichier
    audit_piege = audit_project_structure(empty_dir)
    assert audit_piege["has_src"] is False and audit_piege["has_readme"] is False, (
        "Un fichier nommé 'src' ou un dossier nommé 'README.md' ne doivent pas être validés."
    )

    complete_dir = tmp_path / "complet"
    scaffold_project(complete_dir, "Stock-Abomey")
    audit_ok = audit_project_structure(complete_dir)
    assert audit_ok == {
        "has_src": True,
        "has_tests": True,
        "has_readme": True,
        "has_requirements": True,
        "has_gitignore": True,
        "missing": [],
    }, f"Audit d'un projet complet inattendu : {audit_ok!r}."
