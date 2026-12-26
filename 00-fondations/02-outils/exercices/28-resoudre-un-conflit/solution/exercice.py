"""Solution de référence : résoudre un conflit de fusion avec Git."""

from __future__ import annotations

import subprocess
from pathlib import Path

# Les trois marqueurs de conflit que Git écrit en début de ligne.
CONFLICT_MARKERS = ("<<<<<<<", "=======", ">>>>>>>")

# Les codes de `git status -s` qui signalent un fichier en conflit.
# Le cours montre UU (modifié des deux côtés) ; les autres sont plus rares.
UNMERGED_CODES = {"UU", "AA", "DD", "AU", "UA", "DU", "UD"}


def _run_git(repo_dir: Path | str, args: list[str]) -> subprocess.CompletedProcess:
    """Lance `git <args>` dans `repo_dir` et renvoie le résultat, sans lever d'erreur.

    Le résultat a trois attributs utiles : `returncode` (0 si tout va bien),
    `stdout` (ce que Git affiche) et `stderr` (ses messages d'erreur).
    """
    return subprocess.run(
        ["git", *args],
        cwd=repo_dir,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def _merge_in_progress(repo_dir: Path | str) -> bool:
    """Dit si une fusion est en pause : Git garde alors le fichier .git/MERGE_HEAD."""
    return (Path(repo_dir) / ".git" / "MERGE_HEAD").is_file()


def _conflicted_files(repo_dir: Path | str) -> list[str]:
    """Renvoie la liste triée des fichiers encore en conflit, d'après `git status -s`."""
    status = _run_git(repo_dir, ["status", "-s"]).stdout
    files = []
    for line in status.splitlines():
        # Chaque ligne a la forme « XY nom-du-fichier » : deux lettres, un espace, le nom.
        if line[:2] in UNMERGED_CODES:
            files.append(line[3:])
    return sorted(files)


def merge_and_list_conflicts(repo_dir: Path | str, branch: str) -> list[str]:
    """Fusionne `branch` dans la branche courante et renvoie les fichiers en conflit."""
    # 1. La fusion, sans ouvrir d'éditeur pour le message.
    merge = _run_git(repo_dir, ["merge", "--no-edit", branch])

    # 2. Les fichiers en conflit, s'il y en a.
    conflicts = _conflicted_files(repo_dir)
    if merge.returncode != 0 and not conflicts:
        # Git a refusé sans conflit : branche inexistante, travail non enregistré…
        raise ValueError(f"La fusion de {branch!r} a échoué : {merge.stderr.strip()}")
    return conflicts


def resolve_file(repo_dir: Path | str, path: str, final_text: str) -> None:
    """Écrit le contenu final d'un fichier en conflit, puis le marque comme résolu."""
    # 1. Le fichier doit être en conflit.
    if path not in _conflicted_files(repo_dir):
        raise ValueError(f"{path!r} n'est pas un fichier en conflit.")

    # 2. Le texte final ne doit garder aucun marqueur en début de ligne.
    for number, line in enumerate(final_text.splitlines(), start=1):
        if line.startswith(CONFLICT_MARKERS):
            raise ValueError(
                f"Ligne {number} : le marqueur de conflit {line!r} est encore là."
            )

    # 3. On écrit le contenu final, puis `git add` dit à Git que le conflit est résolu.
    (Path(repo_dir) / path).write_text(final_text, encoding="utf-8")
    _run_git(repo_dir, ["add", path])


def finish_merge(repo_dir: Path | str, message: str) -> str:
    """Crée le merge commit et renvoie son hash complet."""
    if not _merge_in_progress(repo_dir):
        raise ValueError("Aucune fusion n'est en cours : rien à terminer.")
    remaining = _conflicted_files(repo_dir)
    if remaining:
        raise ValueError(f"Ces fichiers sont encore en conflit : {remaining}")

    commit = _run_git(repo_dir, ["commit", "-m", message])
    if commit.returncode != 0:
        raise ValueError(f"Le merge commit a échoué : {commit.stderr.strip()}")
    return _run_git(repo_dir, ["log", "-1", "--format=%H"]).stdout.strip()


def abort_merge(repo_dir: Path | str) -> None:
    """Abandonne la fusion en cours et remet le dépôt dans l'état d'avant."""
    if not _merge_in_progress(repo_dir):
        raise ValueError("Aucune fusion n'est en cours : rien à abandonner.")
    abort = _run_git(repo_dir, ["merge", "--abort"])
    if abort.returncode != 0:
        raise ValueError(f"L'abandon de la fusion a échoué : {abort.stderr.strip()}")
