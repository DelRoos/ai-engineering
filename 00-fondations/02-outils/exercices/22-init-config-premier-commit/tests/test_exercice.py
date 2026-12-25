"""Tests de l'exercice « Initialiser un dépôt Git, le configurer et créer le premier commit »."""

import subprocess

import pytest
from exercice import (
    init_and_configure_repo,
    inspect_repo_zones,
    stage_and_commit,
)


def test_init_and_configure_repo(tmp_path):
    repo_dir = tmp_path / "cooperative-kara"
    res = init_and_configure_repo(
        repo_dir,
        user_name="Awa Traoré",
        user_email="awa@kara-karite.tg",
        default_branch="main",
    )

    assert res["git_dir_exists"] is True, (
        f"Le dossier .git doit exister après git init : {res}"
    )
    assert res["branch"] == "main", (
        f"Branche initiale 'main' attendue, obtenu : {res['branch']!r}"
    )
    assert res["user_name"] == "Awa Traoré", (
        f"user.name local attendu 'Awa Traoré', obtenu : {res['user_name']!r}"
    )
    assert res["user_email"] == "awa@kara-karite.tg", (
        f"user.email local attendu 'awa@kara-karite.tg', obtenu : {res['user_email']!r}"
    )

    # Vérifie que core.editor est bien configuré en local.
    editor = subprocess.run(
        ["git", "config", "--local", "core.editor"],
        cwd=repo_dir,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    assert editor == "nano", (
        f"core.editor local attendu 'nano', obtenu : {editor!r}"
    )

    # Vérifie le nom de branche personnalisé.
    repo_dev = tmp_path / "depot-dev"
    res_dev = init_and_configure_repo(
        repo_dev,
        user_name="Koffi Mensah",
        user_email="koffi@lome-dev.tg",
        default_branch="trunk",
    )
    assert res_dev["branch"] == "trunk", (
        f"Branche 'trunk' attendue quand default_branch='trunk' : {res_dev}"
    )

    for bad_args in (
        ("", "awa@kara.tg", "main"),
        ("Awa", "pas-un-email", "main"),
        ("Awa", "awa@kara.tg", "branche invalide"),
    ):
        with pytest.raises(ValueError):
            init_and_configure_repo(tmp_path / "bad", *bad_args)


def test_stage_and_commit_et_zones(tmp_path):
    repo_dir = tmp_path / "site-kara"
    init_and_configure_repo(
        repo_dir,
        user_name="Koffi Mensah",
        user_email="koffi@kara-karite.tg",
    )

    (repo_dir / "index.md").write_text("# Accueil Kara\n", encoding="utf-8")
    (repo_dir / "tarifs.py").write_text("PRIX_KG = 2800\n", encoding="utf-8")
    (repo_dir / "brouillon.txt").write_text("Idées diverses\n", encoding="utf-8")

    zones_avant = inspect_repo_zones(repo_dir)
    assert zones_avant == {
        "staged": [],
        "unstaged": [],
        "untracked": ["brouillon.txt", "index.md", "tarifs.py"],
        "tracked": [],
    }, f"Avant git add, tous les fichiers doivent être untracked : {zones_avant}"

    commit_info = stage_and_commit(
        repo_dir,
        ["index.md", "tarifs.py"],
        "Ajouter l'accueil et les tarifs",
    )
    assert len(commit_info["commit_hash"]) == 40, (
        f"Un hash SHA-1 complet de 40 caractères est attendu : {commit_info}"
    )
    assert commit_info["commit_hash"].startswith(commit_info["short_hash"]), (
        f"Le hash court doit être un préfixe du hash complet : {commit_info}"
    )
    assert commit_info["message"] == "Ajouter l'accueil et les tarifs", (
        f"Message de commit inattendu : {commit_info}"
    )
    assert commit_info["committed_files"] == ["index.md", "tarifs.py"], (
        f"Seuls index.md et tarifs.py doivent entrer dans le commit : {commit_info}"
    )

    # Modifie tarifs.py après le commit et ajoute un fichier stagé.
    (repo_dir / "tarifs.py").write_text("PRIX_KG = 3000\n", encoding="utf-8")
    (repo_dir / "contact.md").write_text("Kara, Togo\n", encoding="utf-8")
    subprocess.run(["git", "add", "contact.md"], cwd=repo_dir, check=True)

    zones_apres = inspect_repo_zones(repo_dir)
    assert zones_apres == {
        "staged": ["contact.md"],
        "unstaged": ["tarifs.py"],
        "untracked": ["brouillon.txt"],
        "tracked": ["contact.md", "index.md", "tarifs.py"],
    }, f"Zones attendues après ajout de contact.md et édition de tarifs.py : {zones_apres}"

    with pytest.raises(ValueError):
        stage_and_commit(repo_dir, [], "Message")
    with pytest.raises(ValueError):
        stage_and_commit(repo_dir, ["index.md"], "   ")
    with pytest.raises(ValueError):
        stage_and_commit(repo_dir, ["absent.md"], "Fichier absent")
    with pytest.raises(ValueError):
        inspect_repo_zones(tmp_path / "pas-un-depot")
