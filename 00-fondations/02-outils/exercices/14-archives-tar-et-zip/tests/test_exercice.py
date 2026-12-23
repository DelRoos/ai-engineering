"""Tests de l'exercice « Archives tar.gz, zip et extraction sécurisée »."""

import tarfile
import zipfile
from pathlib import Path

import pytest
from exercice import (
    create_tar_gz,
    has_unsafe_paths,
    list_archive_members,
    safe_extract_archive,
)


def test_has_unsafe_paths():
    assert has_unsafe_paths(["kara/README.md", "kara/pages/index.html"]) == [], (
        "Des chemins relatifs simples doivent être jugés sûrs."
    )
    suspects = has_unsafe_paths([
        "kara/README.md",
        "../secret.env",
        "kara/../../etc/passwd",
        "/etc/shadow",
        "C:\\Windows\\system.ini",
    ])
    assert suspects == [
        "../secret.env",
        "kara/../../etc/passwd",
        "/etc/shadow",
        "C:\\Windows\\system.ini",
    ], f"Tous les chemins absolus ou avec '..' doivent être détectés : {suspects}"


def test_create_list_and_safe_extract_tar_gz(tmp_path: Path):
    source = tmp_path / "coop_kara"
    (source / "pages").mkdir(parents=True)
    (source / "README.md").write_text("# Coopérative Kara\n", encoding="utf-8")
    (source / "pages" / "tarifs.txt").write_text("Beurre 2500 FCFA\n", encoding="utf-8")

    archive = tmp_path / "sauvegarde.tar.gz"
    membres = create_tar_gz(source, archive)
    assert archive.exists(), "L'archive .tar.gz doit être créée sur le disque."
    assert "coop_kara/README.md" in membres and "coop_kara/pages/tarifs.txt" in membres, (
        f"Les fichiers du dossier source doivent figurer dans l'archive : {membres}"
    )

    cible = tmp_path / "deploiement"
    extraits = safe_extract_archive(archive, cible)
    assert extraits == membres, "Les membres extraits doivent correspondre à la liste inspectée."
    assert (cible / "coop_kara" / "pages" / "tarifs.txt").read_text(encoding="utf-8") == (
        "Beurre 2500 FCFA\n"
    ), "Le contenu extrait doit être identique au fichier d'origine."


def test_zip_et_blocage_path_traversal(tmp_path: Path):
    # Archive ZIP saine
    ok_zip = tmp_path / "sain.zip"
    with zipfile.ZipFile(ok_zip, "w") as zf:
        zf.writestr("export/lot1.csv", "lot,poids\nKAR-01,25\n")

    assert list_archive_members(ok_zip) == ["export/lot1.csv"], (
        "list_archive_members doit lister le contenu du ZIP sans l'extraire."
    )
    dest_ok = tmp_path / "ok_out"
    safe_extract_archive(ok_zip, dest_ok)
    assert (dest_ok / "export" / "lot1.csv").exists(), "Le fichier ZIP sain doit être extrait."

    # Archive ZIP piégée avec '..' -> doit bloquer avant toute extraction
    evil_zip = tmp_path / "piege.zip"
    with zipfile.ZipFile(evil_zip, "w") as zf:
        zf.writestr("normal.txt", "ok")
        zf.writestr("../../hors_cible.txt", "danger")

    dest_evil = tmp_path / "evil_out"
    with pytest.raises(ValueError):
        safe_extract_archive(evil_zip, dest_evil)
    assert not (dest_evil / "normal.txt").exists(), (
        "Aucun fichier ne doit être extrait si l'archive contient un chemin dangereux."
    )

    # Archive tar.gz piégée
    evil_tar = tmp_path / "piege.tar.gz"
    dummy = tmp_path / "dummy.txt"
    dummy.write_text("x", encoding="utf-8")
    with tarfile.open(evil_tar, "w:gz") as tf:
        tf.add(dummy, arcname="../evasion.txt")

    with pytest.raises(ValueError):
        safe_extract_archive(evil_tar, dest_evil)

    with pytest.raises(FileNotFoundError):
        list_archive_members(tmp_path / "absent.zip")
    with pytest.raises(ValueError):
        bad_ext = tmp_path / "archive.rar"
        bad_ext.write_text("rar", encoding="utf-8")
        list_archive_members(bad_ext)
    with pytest.raises(ValueError):
        create_tar_gz(tmp_path / "dossier_inexistant", tmp_path / "out.tar.gz")
