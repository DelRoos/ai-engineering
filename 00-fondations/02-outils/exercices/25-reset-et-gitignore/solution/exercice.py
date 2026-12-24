"""Solution de référence : maîtriser git reset et protéger son dépôt avec .gitignore."""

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


def reset_last_commit(
    repo_dir: Path | str,
    mode: str = "mixed",
    target: str = "HEAD~1",
) -> dict[str, object]:
    """Déplace HEAD vers `target` selon `mode` ('soft', 'mixed' ou 'hard')."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")
    if mode not in {"soft", "mixed", "hard"}:
        raise ValueError("mode doit valoir 'soft', 'mixed' ou 'hard'.")
    if not isinstance(target, str) or not target.strip():
        raise ValueError("target doit être une référence Git non vide.")

    _run_git(repo_path, ["reset", f"--{mode}", target.strip()])

    head_hash = _run_git(repo_path, ["rev-parse", "HEAD"])
    orig_head_hash = _run_git(repo_path, ["rev-parse", "ORIG_HEAD"])
    status_raw = _run_git(repo_path, ["status", "--porcelain"])

    staged_files: list[str] = []
    unstaged_files: list[str] = []
    for line in status_raw.splitlines():
        if not line:
            continue
        code = line[:2]
        file_path = line[3:]
        if code == "??":
            continue
        if code[0] != " ":
            staged_files.append(file_path)
        if code[1] != " ":
            unstaged_files.append(file_path)

    return {
        "mode": mode,
        "head_hash": head_hash,
        "orig_head_hash": orig_head_hash,
        "staged_files": sorted(staged_files),
        "unstaged_files": sorted(unstaged_files),
    }


def write_python_gitignore(
    repo_dir: Path | str,
    extra_patterns: list[str] | None = None,
) -> str:
    """Écrit un `.gitignore` adapté à Python et aux secrets à la racine du dépôt."""
    repo_path = Path(repo_dir)
    if not repo_path.is_dir():
        raise ValueError("Le dossier indiqué n'existe pas.")

    base_patterns = [
        ".venv/",
        "__pycache__/",
        "*.pyc",
        "*.log",
        ".env",
        ".vscode/",
    ]
    patterns: list[str] = []
    seen: set[str] = set()

    for raw in base_patterns + (extra_patterns or []):
        if not isinstance(raw, str):
            raise TypeError("Chaque motif de .gitignore doit être une chaîne.")
        cleaned = raw.strip()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            patterns.append(cleaned)

    content = "\n".join(patterns) + "\n"
    (repo_path / ".gitignore").write_text(content, encoding="utf-8")
    return content


def untrack_secret_file(
    repo_dir: Path | str,
    secret_path: str,
    commit_message: str = "Stop tracking secret file",
) -> dict[str, object]:
    """Retire un fichier sensible déjà suivi via `git rm --cached` et l'ignore."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")
    if not isinstance(secret_path, str) or not secret_path.strip():
        raise ValueError("secret_path doit être un chemin non vide.")
    if not isinstance(commit_message, str) or not commit_message.strip():
        raise ValueError("commit_message doit être non vide.")

    rel_secret = secret_path.strip()
    # Vérifie que le fichier est bien suivi avant de le retirer de l'index.
    _run_git(repo_path, ["ls-files", "--error-unmatch", "--", rel_secret])

    gitignore_file = repo_path / ".gitignore"
    existing_lines = (
        gitignore_file.read_text(encoding="utf-8").splitlines()
        if gitignore_file.exists()
        else []
    )
    if rel_secret not in existing_lines:
        existing_lines.append(rel_secret)
        gitignore_file.write_text(
            "\n".join(existing_lines) + "\n", encoding="utf-8"
        )

    _run_git(repo_path, ["rm", "--cached", "--", rel_secret])
    _run_git(repo_path, ["add", ".gitignore"])
    _run_git(repo_path, ["commit", "-m", commit_message.strip()])

    still_tracked = _run_git(repo_path, ["ls-files", "--", rel_secret])
    ignored_check = subprocess.run(
        ["git", "check-ignore", "-q", rel_secret],
        cwd=repo_path,
        check=False,
    )

    return {
        "untracked_file": rel_secret,
        "still_on_disk": (repo_path / rel_secret).exists(),
        "still_tracked": bool(still_tracked.strip()),
        "ignored_by_git": ignored_check.returncode == 0,
        "commit_hash": _run_git(repo_path, ["rev-parse", "HEAD"]),
    }
