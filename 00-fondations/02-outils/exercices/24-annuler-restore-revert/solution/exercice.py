"""Solution de référence : revenir en arrière avec git restore et git revert."""

from __future__ import annotations

import subprocess
from pathlib import Path


def _run_git(repo_path: Path, args: list[str]) -> str:
    """Exécute une commande Git dans `repo_path` et renvoie stdout."""
    result = subprocess.run(
        ["git", *args],
        cwd=repo_path,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if result.returncode != 0:
        raise ValueError(
            f"Erreur Git ({' '.join(args)}) : {result.stderr.strip() or result.stdout.strip()}"
        )
    return result.stdout.rstrip("\r\n")


def discard_working_changes(repo_dir: Path | str, file_path: str) -> str:
    """Annule les modifications non indexées de `file_path` avec `git restore`."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")
    if not isinstance(file_path, str) or not file_path.strip():
        raise ValueError("file_path doit être un chemin non vide.")

    rel_path = file_path.strip()
    # Vérifie que le fichier est déjà suivi par Git avant de lancer restore.
    _run_git(repo_path, ["ls-files", "--error-unmatch", "--", rel_path])
    _run_git(repo_path, ["restore", "--", rel_path])
    return (repo_path / rel_path).read_text(encoding="utf-8")


def unstage_preserving_worktree(
    repo_dir: Path | str,
    file_path: str,
) -> dict[str, object]:
    """Retire `file_path` de la staging area sans perdre les modifications sur disque."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")
    if not isinstance(file_path, str) or not file_path.strip():
        raise ValueError("file_path doit être un chemin non vide.")

    rel_path = file_path.strip()
    target_file = repo_path / rel_path
    if not target_file.exists():
        raise ValueError(f"Fichier introuvable sur le disque : {rel_path}")

    _run_git(repo_path, ["restore", "--staged", "--", rel_path])
    status_line = _run_git(repo_path, ["status", "--porcelain", "--", rel_path])
    status_code = status_line[:2] if status_line else ""
    disk_content = target_file.read_text(encoding="utf-8")

    return {
        "file": rel_path,
        "status_code": status_code,
        "content_preserved": True,
        "content": disk_content,
    }


def revert_commit_safely(
    repo_dir: Path | str,
    commit_ref: str = "HEAD",
) -> dict[str, object]:
    """Annule un commit passé en créant un nouveau commit inverse avec `git revert --no-edit`."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")
    if not isinstance(commit_ref, str) or not commit_ref.strip():
        raise ValueError("commit_ref doit être une référence non vide.")

    dirty_tracked = _run_git(
        repo_path, ["status", "--porcelain", "--untracked-files=no"]
    )
    if dirty_tracked.strip():
        raise ValueError(
            "Le working tree doit être propre avant de lancer git revert."
        )

    clean_ref = commit_ref.strip()
    count_before = int(_run_git(repo_path, ["rev-list", "--count", "HEAD"]))
    _run_git(repo_path, ["revert", "--no-edit", clean_ref])
    count_after = int(_run_git(repo_path, ["rev-list", "--count", "HEAD"]))

    meta = _run_git(repo_path, ["log", "-1", "--format=%H%n%s"]).splitlines()
    return {
        "reverted_ref": clean_ref,
        "new_commit_hash": meta[0],
        "new_commit_subject": meta[1],
        "commit_count_before": count_before,
        "commit_count_after": count_after,
    }
