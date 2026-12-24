"""Solution de référence : analyser status, log, diff et show dans un dépôt Git."""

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


def _count_diff_changes(diff_text: str) -> tuple[int, int]:
    """Compte les lignes ajoutées (+) et supprimées (-) hors en-têtes +++/---."""
    additions = 0
    deletions = 0
    for line in diff_text.splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            additions += 1
        elif line.startswith("-") and not line.startswith("---"):
            deletions += 1
    return additions, deletions


def parse_git_status_porcelain(porcelain_output: str) -> dict[str, list[str]]:
    """Analyse une sortie `git status --porcelain` en quatre listes triées."""
    if not isinstance(porcelain_output, str):
        raise TypeError("porcelain_output doit être une chaîne de caractères.")

    staged: list[str] = []
    unstaged: list[str] = []
    untracked: list[str] = []
    both_modified: list[str] = []

    for raw_line in porcelain_output.splitlines():
        line = raw_line.rstrip("\r\n")
        if not line:
            continue
        if len(line) < 4 or line[2] != " ":
            raise ValueError(f"Ligne porcelain invalide : {raw_line!r}")

        index_code = line[0]
        worktree_code = line[1]
        file_path = line[3:]

        if index_code == "?" and worktree_code == "?":
            untracked.append(file_path)
            continue

        if index_code in {"A", "M", "D", "R"}:
            staged.append(file_path)
        if worktree_code in {"M", "D"}:
            unstaged.append(file_path)
        if index_code != " " and worktree_code != " ":
            both_modified.append(file_path)

    return {
        "staged": sorted(staged),
        "unstaged": sorted(unstaged),
        "untracked": sorted(untracked),
        "both_modified": sorted(both_modified),
    }


def inspect_working_and_staged_diffs(repo_dir: Path | str) -> dict[str, object]:
    """Compare working tree vs staging area (`git diff`) et staging area vs HEAD (`--staged`)."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")

    unstaged_diff = _run_git(repo_path, ["diff"])
    staged_diff = _run_git(repo_path, ["diff", "--staged"])
    unstaged_names = _run_git(repo_path, ["diff", "--name-only"])
    staged_names = _run_git(repo_path, ["diff", "--staged", "--name-only"])

    unstaged_add, unstaged_del = _count_diff_changes(unstaged_diff)
    staged_add, staged_del = _count_diff_changes(staged_diff)

    return {
        "unstaged_files": sorted(
            name for name in unstaged_names.splitlines() if name.strip()
        ),
        "staged_files": sorted(
            name for name in staged_names.splitlines() if name.strip()
        ),
        "unstaged_additions": unstaged_add,
        "unstaged_deletions": unstaged_del,
        "staged_additions": staged_add,
        "staged_deletions": staged_del,
        "unstaged_diff": unstaged_diff,
        "staged_diff": staged_diff,
    }


def read_commit_history(
    repo_dir: Path | str,
    limit: int = 5,
    commit_ref: str = "HEAD",
) -> dict[str, object]:
    """Lit `git log --oneline -n <limit>` et inspecte `commit_ref` avec `git show`."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError("Le dossier indiqué n'est pas un dépôt Git.")
    if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
        raise ValueError("limit doit être un entier strictement positif.")
    if not isinstance(commit_ref, str) or not commit_ref.strip():
        raise ValueError("commit_ref doit être une référence non vide.")

    clean_ref = commit_ref.strip()
    log_raw = _run_git(repo_path, ["log", "--oneline", "-n", str(limit)])
    commits: list[dict[str, str]] = []
    for line in log_raw.splitlines():
        if not line.strip():
            continue
        short_hash, subject = line.split(" ", 1)
        commits.append({"short_hash": short_hash, "subject": subject})

    meta_raw = _run_git(
        repo_path, ["show", "--no-patch", "--format=%H%n%an%n%s", clean_ref]
    )
    meta_lines = meta_raw.splitlines()
    if len(meta_lines) < 3:
        raise ValueError(f"Impossible de lire les métadonnées de {clean_ref!r}.")

    show_output = _run_git(repo_path, ["show", clean_ref])

    return {
        "commits": commits,
        "inspected_hash": meta_lines[0],
        "inspected_author": meta_lines[1],
        "inspected_subject": meta_lines[2],
        "show_output": show_output,
    }
