"""Tests de l'exercice « Analyser status, log, diff et show dans un dépôt Git »."""

import subprocess

import pytest
from exercice import (
    inspect_working_and_staged_diffs,
    parse_git_status_porcelain,
    read_commit_history,
)


def _init_repo_with_commits(repo_dir):
    """Crée un dépôt Git local avec deux commits pour les tests."""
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

    (repo_dir / "catalogue.md").write_text(
        "# Catalogue\nBeurre brut : 2500 FCFA\nSavon : 1000 FCFA\n",
        encoding="utf-8",
    )
    (repo_dir / "livraison.md").write_text(
        "Kara : 500 FCFA\nLome : 1500 FCFA\n",
        encoding="utf-8",
    )
    subprocess.run(["git", "add", "."], cwd=repo_dir, check=True)
    subprocess.run(
        ["git", "commit", "-m", "Ajouter le catalogue et la livraison"],
        cwd=repo_dir,
        check=True,
    )

    (repo_dir / "livraison.md").write_text(
        "Kara : gratuit\nLome : 1500 FCFA\n",
        encoding="utf-8",
    )
    subprocess.run(["git", "add", "livraison.md"], cwd=repo_dir, check=True)
    subprocess.run(
        ["git", "commit", "-m", "Rendre la livraison gratuite a Kara"],
        cwd=repo_dir,
        check=True,
    )


def test_parse_git_status_porcelain():
    sample = "MM catalogue.md\n M livraison.md\nA  prix.py\n?? notes.txt\n"
    res = parse_git_status_porcelain(sample)
    assert res == {
        "staged": ["catalogue.md", "prix.py"],
        "unstaged": ["catalogue.md", "livraison.md"],
        "untracked": ["notes.txt"],
        "both_modified": ["catalogue.md"],
    }, f"Analyse porcelain incorrecte : {res}"

    assert parse_git_status_porcelain("") == {
        "staged": [],
        "unstaged": [],
        "untracked": [],
        "both_modified": [],
    }, "Une sortie porcelain vide doit renvoyer quatre listes vides."

    for invalid in (123, "X", "M catalogue.md"):
        with pytest.raises((TypeError, ValueError)):
            parse_git_status_porcelain(invalid)  # type: ignore[arg-type]


def test_inspect_working_and_staged_diffs(tmp_path):
    repo_dir = tmp_path / "kara-diff"
    _init_repo_with_commits(repo_dir)

    # 1. Modification indexée sur catalogue.md (+1 ligne, -1 ligne)
    (repo_dir / "catalogue.md").write_text(
        "# Catalogue\nBeurre brut : 2800 FCFA\nSavon : 1000 FCFA\n",
        encoding="utf-8",
    )
    subprocess.run(["git", "add", "catalogue.md"], cwd=repo_dir, check=True)

    # 2. Nouvelle modification non indexée sur catalogue.md (+1 ligne)
    (repo_dir / "catalogue.md").write_text(
        "# Catalogue\nBeurre brut : 2800 FCFA\nSavon : 1000 FCFA\nHuile : 2200 FCFA\n",
        encoding="utf-8",
    )
    # 3. Modification non indexée sur livraison.md (+1, -1)
    (repo_dir / "livraison.md").write_text(
        "Kara : gratuit\nLome : 1200 FCFA\n",
        encoding="utf-8",
    )

    diffs = inspect_working_and_staged_diffs(repo_dir)
    assert diffs["staged_files"] == ["catalogue.md"], (
        f"Seul catalogue.md est stagé : {diffs['staged_files']}"
    )
    assert diffs["unstaged_files"] == ["catalogue.md", "livraison.md"], (
        f"catalogue.md et livraison.md ont des edits non stagés : {diffs['unstaged_files']}"
    )
    assert diffs["staged_additions"] == 1 and diffs["staged_deletions"] == 1, (
        f"Le diff stagé doit compter 1 ajout et 1 suppression : {diffs}"
    )
    assert diffs["unstaged_additions"] == 2 and diffs["unstaged_deletions"] == 1, (
        f"Le diff non stagé doit compter 2 ajouts et 1 suppression : {diffs}"
    )
    assert "2800 FCFA" in diffs["staged_diff"], (
        "staged_diff doit contenir la ligne modifiée et indexée '2800 FCFA'."
    )
    assert "Huile : 2200 FCFA" in diffs["unstaged_diff"], (
        "unstaged_diff doit contenir la ligne non indexée 'Huile : 2200 FCFA'."
    )

    with pytest.raises(ValueError):
        inspect_working_and_staged_diffs(tmp_path / "absent")


def test_read_commit_history(tmp_path):
    repo_dir = tmp_path / "kara-log"
    _init_repo_with_commits(repo_dir)

    hist_top = read_commit_history(repo_dir, limit=1, commit_ref="HEAD")
    assert len(hist_top["commits"]) == 1, (
        f"limit=1 doit renvoyer exactement 1 commit : {hist_top['commits']}"
    )
    assert hist_top["commits"][0]["subject"] == "Rendre la livraison gratuite a Kara", (
        f"Sujet du dernier commit inattendu : {hist_top['commits']}"
    )
    assert hist_top["inspected_author"] == "Aïcha Diallo", (
        f"Auteur attendu 'Aïcha Diallo', obtenu : {hist_top['inspected_author']!r}"
    )
    assert len(hist_top["inspected_hash"]) == 40, (
        f"Hash SHA-1 complet de 40 caractères attendu : {hist_top['inspected_hash']!r}"
    )
    assert "Kara : gratuit" in hist_top["show_output"], (
        "show_output doit contenir le diff du commit inspecté."
    )

    # Inspecte le premier commit via HEAD~1
    hist_all = read_commit_history(repo_dir, limit=5, commit_ref="HEAD~1")
    assert len(hist_all["commits"]) == 2, (
        f"2 commits attendus dans l'historique complet : {hist_all['commits']}"
    )
    assert hist_all["inspected_subject"] == "Ajouter le catalogue et la livraison", (
        f"Sujet de HEAD~1 inattendu : {hist_all['inspected_subject']!r}"
    )

    with pytest.raises(ValueError):
        read_commit_history(repo_dir, limit=0)
    with pytest.raises(ValueError):
        read_commit_history(repo_dir, limit=True)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        read_commit_history(repo_dir, limit=2, commit_ref="commit-inexistant")
