"""Tests de l'exercice « Jokers du shell et gestion des fichiers »."""

from pathlib import Path

import pytest
from exercice import apply_file_command, expand_glob


def test_expand_glob_motifs_et_fichiers_caches():
    fichiers = [
        "index.md",
        "karite-1.md",
        "karite-2.md",
        "karite-10.md",
        "karite-A.md",
        "prix.py",
        ".gitignore",
        ".env",
    ]

    assert expand_glob(fichiers, "*.md") == [
        "index.md",
        "karite-1.md",
        "karite-10.md",
        "karite-2.md",
        "karite-A.md",
    ], "*.md doit retourner tous les fichiers .md triés, sans les fichiers cachés."

    assert expand_glob(fichiers, "karite-?.md") == [
        "karite-1.md",
        "karite-2.md",
        "karite-A.md",
    ], "? correspond à exactement un caractère (donc exclut karite-10.md)."

    assert expand_glob(fichiers, "karite-[12].md") == [
        "karite-1.md",
        "karite-2.md",
    ], "[12] ne doit sélectionner que 1 ou 2 (et respecter la casse)."

    assert expand_glob(fichiers, "*") == [
        "index.md",
        "karite-1.md",
        "karite-10.md",
        "karite-2.md",
        "karite-A.md",
        "prix.py",
    ], "* sans point initial doit ignorer .gitignore et .env."

    assert expand_glob(fichiers, ".*") == [".env", ".gitignore"], (
        "Un motif commençant par '.' doit inclure les fichiers cachés."
    )


def test_apply_file_command_creation_copie_deplacement(tmp_path: Path):
    assert apply_file_command(tmp_path, "mkdir -p cooperative-kara/pages cooperative-kara/scripts") == "OK", (
        "mkdir -p doit créer les dossiers parents et renvoyer 'OK'."
    )
    assert (tmp_path / "cooperative-kara" / "pages").is_dir(), (
        "Le sous-dossier cooperative-kara/pages doit exister."
    )

    with pytest.raises(FileExistsError):
        apply_file_command(tmp_path, "mkdir cooperative-kara")

    apply_file_command(tmp_path, "touch cooperative-kara/pages/beurre.md")
    assert (tmp_path / "cooperative-kara" / "pages" / "beurre.md").is_file(), (
        "touch doit créer le fichier vide beurre.md."
    )

    # cp sans -r sur un dossier doit échouer
    with pytest.raises(IsADirectoryError):
        apply_file_command(tmp_path, "cp cooperative-kara/pages cooperative-kara/pages-copie")

    apply_file_command(tmp_path, "cp -r cooperative-kara/pages cooperative-kara/pages-copie")
    assert (tmp_path / "cooperative-kara" / "pages-copie" / "beurre.md").is_file(), (
        "cp -r doit copier le dossier et son contenu."
    )

    apply_file_command(tmp_path, "mv cooperative-kara/pages/beurre.md cooperative-kara/scripts/beurre.md")
    assert not (tmp_path / "cooperative-kara" / "pages" / "beurre.md").exists(), (
        "mv doit déplacer le fichier source."
    )
    assert (tmp_path / "cooperative-kara" / "scripts" / "beurre.md").is_file(), (
        "mv doit placer le fichier à la destination."
    )


def test_apply_file_command_suppression_et_erreurs(tmp_path: Path):
    apply_file_command(tmp_path, "mkdir -p vide plein")
    apply_file_command(tmp_path, "touch plein/note.txt")

    apply_file_command(tmp_path, "rmdir vide")
    assert not (tmp_path / "vide").exists(), "rmdir doit supprimer un dossier vide."

    with pytest.raises(OSError):
        apply_file_command(tmp_path, "rmdir plein")

    with pytest.raises(IsADirectoryError):
        apply_file_command(tmp_path, "rm plein")

    apply_file_command(tmp_path, "rm -r plein")
    assert not (tmp_path / "plein").exists(), "rm -r doit supprimer un dossier non vide."

    with pytest.raises(ValueError):
        apply_file_command(tmp_path, "")

    with pytest.raises(ValueError):
        apply_file_command(tmp_path, "commande_inconnue a b")
