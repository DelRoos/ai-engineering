"""Solution de référence : initialiser, configurer et créer le premier commit."""

from __future__ import annotations

import subprocess
from pathlib import Path


def _run_git(repo_path: Path, args: list[str]) -> str:
    """Exécute une commande Git dans `repo_path` et renvoie stdout nettoyé."""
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


def init_and_configure_repo(
    repo_dir: Path | str,
    user_name: str,
    user_email: str,
    default_branch: str = "main",
) -> dict[str, object]:
    """Initialise un dépôt Git et configure l'identité locale et l'éditeur."""
    if not isinstance(user_name, str) or not user_name.strip():
        raise ValueError("user_name doit être une chaîne non vide.")
    if not isinstance(user_email, str) or "@" not in user_email.strip():
        raise ValueError("user_email doit être une adresse e-mail valide.")
    if (
        not isinstance(default_branch, str)
        or not default_branch.strip()
        or any(ch.isspace() for ch in default_branch.strip())
    ):
        raise ValueError("default_branch doit être un nom de branche sans espace.")

    repo_path = Path(repo_dir)
    repo_path.mkdir(parents=True, exist_ok=True)

    branch_name = default_branch.strip()
    clean_name = user_name.strip()
    clean_email = user_email.strip()

    # Initialise le dépôt avec la branche demandée puis configure le niveau local.
    _run_git(repo_path, ["init", "-b", branch_name])
    _run_git(repo_path, ["config", "--local", "user.name", clean_name])
    _run_git(repo_path, ["config", "--local", "user.email", clean_email])
    _run_git(repo_path, ["config", "--local", "core.editor", "nano"])

    return {
        "repo_path": str(repo_path),
        "git_dir_exists": (repo_path / ".git").is_dir(),
        "branch": _run_git(repo_path, ["branch", "--show-current"]),
        "user_name": _run_git(repo_path, ["config", "--local", "user.name"]),
        "user_email": _run_git(repo_path, ["config", "--local", "user.email"]),
    }


def stage_and_commit(
    repo_dir: Path | str,
    files_to_stage: list[str],
    message: str,
) -> dict[str, object]:
    """Ajoute les fichiers choisis dans la staging area puis crée un commit."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")
    if not isinstance(files_to_stage, list) or not files_to_stage:
        raise ValueError("files_to_stage doit contenir au moins un fichier.")
    if not isinstance(message, str) or not message.strip():
        raise ValueError("Le message de commit ne peut pas être vide.")

    cleaned_files: list[str] = []
    for item in files_to_stage:
        if not isinstance(item, str) or not item.strip():
            raise ValueError("Chaque chemin de fichier doit être une chaîne non vide.")
        rel_path = item.strip()
        if not (repo_path / rel_path).exists():
            raise ValueError(f"Fichier introuvable dans le dépôt : {rel_path}")
        cleaned_files.append(rel_path)

    clean_message = message.strip()
    _run_git(repo_path, ["add", "--", *cleaned_files])
    _run_git(repo_path, ["commit", "-m", clean_message])

    full_hash = _run_git(repo_path, ["rev-parse", "HEAD"])
    short_hash = _run_git(repo_path, ["rev-parse", "--short", "HEAD"])
    committed_raw = _run_git(
        repo_path, ["show", "--name-only", "--format=", "HEAD"]
    )
    committed_files = sorted(
        line.strip() for line in committed_raw.splitlines() if line.strip()
    )

    return {
        "commit_hash": full_hash,
        "short_hash": short_hash,
        "message": clean_message,
        "committed_files": committed_files,
    }


def inspect_repo_zones(repo_dir: Path | str) -> dict[str, list[str]]:
    """Renvoie les fichiers classés par zone : staged, unstaged, untracked, tracked."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")

    status_raw = _run_git(repo_path, ["status", "--porcelain", "-uall"])
    tracked_raw = _run_git(repo_path, ["ls-files"])

    staged: list[str] = []
    unstaged: list[str] = []
    untracked: list[str] = []

    for line in status_raw.splitlines():
        if not line:
            continue
        code = line[:2]
        filename = line[3:]
        if code == "??":
            untracked.append(filename)
            continue
        if code[0] != " ":
            staged.append(filename)
        if code[1] != " ":
            unstaged.append(filename)

    tracked = sorted(
        line.strip() for line in tracked_raw.splitlines() if line.strip()
    )

    return {
        "staged": sorted(staged),
        "unstaged": sorted(unstaged),
        "untracked": sorted(untracked),
        "tracked": tracked,
    }
