"""Solution de référence : marquer et gérer les versions avec git tag."""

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


def create_release_tag(
    repo_dir: Path | str,
    tag_name: str,
    message: str | None = None,
    target_commit: str | None = None,
) -> dict[str, object]:
    """Crée un tag léger (message=None) ou annoté (message fourni) sur un commit."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")
    if (
        not isinstance(tag_name, str)
        or not tag_name.strip()
        or any(ch.isspace() for ch in tag_name.strip())
    ):
        raise ValueError("tag_name doit être un nom de tag non vide sans espace.")

    clean_tag = tag_name.strip()
    args = ["tag"]
    annotated = message is not None

    if annotated:
        if not isinstance(message, str) or not message.strip():
            raise ValueError("Le message d'un tag annoté ne peut pas être vide.")
        args.extend(["-a", clean_tag, "-m", message.strip()])
    else:
        args.append(clean_tag)

    if target_commit is not None:
        if not isinstance(target_commit, str) or not target_commit.strip():
            raise ValueError("target_commit doit être une référence non vide.")
        args.append(target_commit.strip())

    _run_git(repo_path, args)
    target_hash = _run_git(repo_path, ["rev-list", "-n", "1", clean_tag])
    show_output = _run_git(repo_path, ["show", clean_tag])

    return {
        "tag_name": clean_tag,
        "annotated": annotated,
        "target_hash": target_hash,
        "show_output": show_output,
    }


def list_and_filter_tags(
    repo_dir: Path | str,
    pattern: str | None = None,
) -> list[str]:
    """Liste les tags locaux, éventuellement filtrés par `pattern` (avec `-l`)."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")

    if pattern is not None:
        if not isinstance(pattern, str) or not pattern.strip():
            raise ValueError("pattern doit être une chaîne non vide.")
        raw = _run_git(repo_path, ["tag", "-l", pattern.strip()])
    else:
        raw = _run_git(repo_path, ["tag"])

    return sorted(line.strip() for line in raw.splitlines() if line.strip())


def delete_local_tag(repo_dir: Path | str, tag_name: str) -> dict[str, object]:
    """Supprime un tag local avec `git tag -d` et renvoie la liste restante."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")
    if not isinstance(tag_name, str) or not tag_name.strip():
        raise ValueError("tag_name doit être un nom de tag non vide.")

    clean_tag = tag_name.strip()
    _run_git(repo_path, ["tag", "-d", clean_tag])

    return {
        "deleted_tag": clean_tag,
        "remaining_tags": list_and_filter_tags(repo_path),
    }
