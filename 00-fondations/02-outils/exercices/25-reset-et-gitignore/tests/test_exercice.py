"""Tests de l'exercice « Maîtriser git reset et protéger son dépôt avec .gitignore »."""

import subprocess

import pytest
from exercice import (
    reset_last_commit,
    untrack_secret_file,
    write_python_gitignore,
)


def _init_repo_two_commits(repo_dir):
    """Initialise un dépôt avec deux commits."""
    repo_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-b", "main"], cwd=repo_dir, check=True)
    subprocess.run(
        ["git", "config", "--local", "user.name", "Aïcha Diallo"],
        cwd=repo_dir,
        check=True,
    )
    subprocess.run(
        ["git", "config", "--local", "user.email", "aicha@kara-karite.tg"],
        cwd=repo_dir,
        check=True,
    )

    (repo_dir / "app.py").write_text("PRICE = 2500\n", encoding="utf-8")
    subprocess.run(["git", "add", "app.py"], cwd=repo_dir, check=True)
    subprocess.run(
        ["git", "commit", "-m", "Commit initial"],
        cwd=repo_dir,
        check=True,
    )

    (repo_dir / "app.py").write_text("PRICE = 2800\n", encoding="utf-8")
    subprocess.run(["git", "add", "app.py"], cwd=repo_dir, check=True)
    subprocess.run(
        ["git", "commit", "-m", "Maj prix"],
        cwd=repo_dir,
        check=True,
    )


def test_reset_last_commit_modes(tmp_path):
    # Mode --soft : garde le changement dans staged_files
    repo_soft = tmp_path / "repo-soft"
    _init_repo_two_commits(repo_soft)
    res_soft = reset_last_commit(repo_soft, mode="soft", target="HEAD~1")
    assert res_soft["staged_files"] == ["app.py"], (
        f"En mode --soft, app.py doit rester stagé : {res_soft}"
    )
    assert res_soft["unstaged_files"] == [], (
        f"En mode --soft, aucun fichier ne doit être unstaged : {res_soft}"
    )
    assert res_soft["head_hash"] != res_soft["orig_head_hash"], (
        "HEAD doit avoir reculé par rapport à ORIG_HEAD."
    )

    # Mode --mixed : sort de la staging area mais garde sur disque
    repo_mixed = tmp_path / "repo-mixed"
    _init_repo_two_commits(repo_mixed)
    res_mixed = reset_last_commit(repo_mixed, mode="mixed", target="HEAD~1")
    assert res_mixed["staged_files"] == [], (
        f"En mode --mixed, la staging area doit être vide : {res_mixed}"
    )
    assert res_mixed["unstaged_files"] == ["app.py"], (
        f"En mode --mixed, app.py doit rester modifié dans le working tree : {res_mixed}"
    )
    assert "2800" in (repo_mixed / "app.py").read_text(encoding="utf-8"), (
        "En mode --mixed, les modifications sur disque doivent être conservées."
    )

    # Mode --hard : écrase aussi le working tree
    repo_hard = tmp_path / "repo-hard"
    _init_repo_two_commits(repo_hard)
    res_hard = reset_last_commit(repo_hard, mode="hard", target="HEAD~1")
    assert res_hard["staged_files"] == [], (
        f"En mode --hard, la staging area doit être vide : {res_hard}"
    )
    assert res_hard["unstaged_files"] == [], (
        f"En mode --hard, le working tree doit être propre : {res_hard}"
    )
    assert "2500" in (repo_hard / "app.py").read_text(encoding="utf-8"), (
        "En mode --hard, app.py doit revenir à 2500."
    )

    with pytest.raises(ValueError):
        reset_last_commit(repo_hard, mode="invalide")


def test_write_python_gitignore(tmp_path):
    repo_dir = tmp_path / "kara-gitignore"
    repo_dir.mkdir()
    subprocess.run(["git", "init", "-b", "main"], cwd=repo_dir, check=True)

    content = write_python_gitignore(
        repo_dir,
        extra_patterns=["*.csv", ".env", "exports/"],
    )
    for motif in (".venv/", "__pycache__/", "*.log", ".env", "*.csv", "exports/"):
        assert motif in content, f"Le motif {motif!r} manque dans .gitignore."
    assert content.count(".env") == 1, "Les doublons doivent être évités."

    # Vérifie avec git status qu'un fichier .venv/ et .env sont bien ignorés
    (repo_dir / ".venv").mkdir()
    (repo_dir / ".venv" / "pyvenv.cfg").write_text("home = /usr\n", encoding="utf-8")
    (repo_dir / ".env").write_text("SECRET=123\n", encoding="utf-8")
    (repo_dir / "main.py").write_text("print('Kara')\n", encoding="utf-8")

    status = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=repo_dir,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    assert ".env" not in status and ".venv" not in status, (
        f".env et .venv/ doivent être ignorés par git status : {status!r}"
    )
    assert "main.py" in status, f"main.py doit rester visible dans git status : {status!r}"

    with pytest.raises(TypeError):
        write_python_gitignore(repo_dir, extra_patterns=[123])  # type: ignore[list-item]


def test_untrack_secret_file(tmp_path):
    repo_dir = tmp_path / "kara-secret"
    _init_repo_two_commits(repo_dir)

    # Ajoute .env par erreur dans un commit
    (repo_dir / ".env").write_text("API_KEY=kara_secret_999\n", encoding="utf-8")
    subprocess.run(["git", "add", ".env"], cwd=repo_dir, check=True)
    subprocess.run(["git", "commit", "-m", "Oups secret"], cwd=repo_dir, check=True)

    res = untrack_secret_file(repo_dir, ".env", "Retirer .env du suivi Git")
    assert res["still_on_disk"] is True, (
        ".env doit rester présent sur le disque après git rm --cached."
    )
    assert res["still_tracked"] is False, (
        ".env ne doit plus être suivi par Git."
    )
    assert res["ignored_by_git"] is True, (
        ".env doit maintenant être ignoré par .gitignore."
    )
    assert len(res["commit_hash"]) == 40, (
        f"Hash SHA-1 complet de 40 caractères attendu : {res}"
    )

    # Un fichier non suivi doit lever ValueError
    (repo_dir / "autre.txt").write_text("libre", encoding="utf-8")
    with pytest.raises(ValueError):
        untrack_secret_file(repo_dir, "autre.txt")
