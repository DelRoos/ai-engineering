"""Tests de l'exercice « Retrouver des fichiers avec find »."""

from pathlib import Path

import pytest
from exercice import find_files, format_find_command


def _creer_arborescence(root: Path) -> None:
    (root / "pages" / "archives").mkdir(parents=True)
    (root / "assets").mkdir()
    (root / "README.md").write_text("# Kara", encoding="utf-8")
    (root / "pages" / "beurre.md").write_text("Beurre", encoding="utf-8")
    (root / "pages" / "Brouillon.MD").write_text("Brouillon", encoding="utf-8")
    (root / "pages" / "archives" / "ancien.md").write_text("Ancien", encoding="utf-8")
    (root / "assets" / "icone.png").write_bytes(b"x" * (12 * 1024))
    (root / "assets" / "banniere.jpg").write_bytes(b"y" * (80 * 1024))


def test_find_files_type_casse_et_maxdepth(tmp_path: Path):
    _creer_arborescence(tmp_path)

    assert find_files(tmp_path, entry_type="f", name_pattern="*.md", ignore_case=False) == [
        "README.md",
        "pages/archives/ancien.md",
        "pages/beurre.md",
    ], "-name '*.md' (sensible à la casse) doit exclure Brouillon.MD."

    assert find_files(tmp_path, entry_type="f", name_pattern="*.md", ignore_case=True) == [
        "README.md",
        "pages/Brouillon.MD",
        "pages/archives/ancien.md",
        "pages/beurre.md",
    ], "-iname '*.md' (insensible à la casse) doit inclure Brouillon.MD."

    assert find_files(tmp_path, maxdepth=1, entry_type="f") == ["README.md"], (
        "-maxdepth 1 -type f ne doit lister que les fichiers directs de root."
    )

    assert find_files(tmp_path, maxdepth=2, entry_type="d") == [
        "assets",
        "pages",
        "pages/archives",
    ], "-maxdepth 2 -type d doit lister les dossiers jusqu'à 2 niveaux."


def test_find_files_taille(tmp_path: Path):
    _creer_arborescence(tmp_path)

    assert find_files(tmp_path, entry_type="f", min_size_kib=50) == [
        "assets/banniere.jpg",
    ], "-size +50k ne doit retenir que les fichiers strictement plus grands que 50 KiB."

    # Exactement 12 KiB : ne doit pas dépasser 12 KiB
    assert find_files(tmp_path, entry_type="f", min_size_kib=12) == [
        "assets/banniere.jpg",
    ], "Un fichier de exactement 12 KiB ne vérifie pas -size +12k (strictement supérieur)."


def test_format_find_command():
    cmd = format_find_command(
        "cooperative-kara",
        maxdepth=2,
        entry_type="f",
        pattern="*.md",
        ignore_case=True,
        exec_cmd="wc -l",
        batch=True,
    )
    assert cmd == "find cooperative-kara -maxdepth 2 -type f -iname '*.md' -exec wc -l {} +", (
        f"Commande find inattendue : {cmd!r}."
    )

    cmd_sep = format_find_command(
        ".",
        entry_type="f",
        pattern="*.py",
        ignore_case=False,
        exec_cmd="head -n 5",
        batch=False,
    )
    assert cmd_sep == r"find . -type f -name '*.py' -exec head -n 5 {} \;", (
        f"Avec batch=False, -exec doit se terminer par \\; : {cmd_sep!r}."
    )

    with pytest.raises(ValueError):
        format_find_command(".", entry_type="x")
