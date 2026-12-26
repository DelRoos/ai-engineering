"""Solution de référence : travailler sur une branche, puis la fusionner dans main."""

from __future__ import annotations

import subprocess
from pathlib import Path

MAIN = "main"


def _run_git(repo_path: Path, args: list[str]) -> str:
    """Lance une commande Git dans `repo_path` et renvoie sa sortie (stdout).

    Si Git échoue (code de retour non nul), lève ValueError avec le message de Git.
    """
    result = subprocess.run(
        ["git", *args],
        cwd=repo_path,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if result.returncode != 0:
        details = result.stderr.strip() or result.stdout.strip()
        raise ValueError(f"Git a refusé « git {' '.join(args)} » : {details}")
    return result.stdout.rstrip("\r\n")


def _check_repo(repo_dir: Path | str) -> Path:
    """Vérifie que `repo_dir` est un dépôt Git et renvoie son chemin."""
    repo_path = Path(repo_dir)
    if not (repo_path / ".git").is_dir():
        raise ValueError(f"Le dossier {repo_path} n'est pas un dépôt Git (pas de dossier .git).")
    return repo_path


def _check_name(name: str) -> str:
    """Vérifie qu'un nom de branche est non vide et sans espace."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Le nom de la branche ne peut pas être vide.")
    if any(char.isspace() for char in name):
        raise ValueError(f"Le nom de branche {name!r} contient un espace : utilise des tirets.")
    return name


def _list_branches(repo_path: Path) -> list[str]:
    """Renvoie la liste triée des branches, lue dans la sortie de `git branch`."""
    lines = _run_git(repo_path, ["branch"]).splitlines()
    # Chaque ligne commence par « * » (branche courante) ou par deux espaces.
    return sorted(line[2:].strip() for line in lines if line.strip())


def _current_branch(repo_path: Path) -> str:
    """Renvoie le nom de la branche courante, celle où se trouve HEAD."""
    return _run_git(repo_path, ["branch", "--show-current"])


def _count_missing_in_main(repo_path: Path, branch: str) -> int:
    """Compte les commits de `branch` qui ne sont pas encore dans main."""
    return int(_run_git(repo_path, ["rev-list", "--count", f"{MAIN}..{branch}"]))


def start_feature(repo_dir: Path | str, name: str) -> str:
    """Crée la branche `name` sur le commit courant, bascule dessus et renvoie la branche courante."""
    repo_path = _check_repo(repo_dir)
    name = _check_name(name)
    if name in _list_branches(repo_path):
        raise ValueError(f"Une branche nommée {name!r} existe déjà : choisis un autre nom.")

    # git switch -c crée la branche puis bascule dessus, en une seule commande.
    _run_git(repo_path, ["switch", "-c", name])
    return _current_branch(repo_path)


def merge_into_main(repo_dir: Path | str, branch: str, no_ff: bool = False) -> dict[str, object]:
    """Ramène `branch` dans main et décrit la fusion obtenue."""
    repo_path = _check_repo(repo_dir)
    branch = _check_name(branch)
    if branch == MAIN:
        raise ValueError("On ne fusionne pas main dans elle-même : donne le nom de la branche à ramener.")
    if branch not in _list_branches(repo_path):
        raise ValueError(f"La branche {branch!r} n'existe pas : vérifie son nom avec git branch.")
    if _count_missing_in_main(repo_path, branch) == 0:
        raise ValueError(f"La branche {branch!r} n'a aucun commit à ramener : main l'a déjà.")

    # La fusion modifie la branche courante : on se place d'abord sur main, qui reçoit.
    _run_git(repo_path, ["switch", MAIN])
    args = ["merge"]
    if no_ff:
        args.append("--no-ff")
    # -m donne le message du merge commit : Git n'ouvre pas d'éditeur.
    args += [branch, "-m", f"Fusion de la branche {branch}"]
    _run_git(repo_path, args)

    # %H donne le hash du bout de main, %P les hashes de ses parents.
    main_hash, *parents = _run_git(repo_path, ["log", "-1", "--format=%H %P", MAIN]).split()
    # Un merge commit a deux parents ; après un fast-forward, le bout de main en a un seul.
    merge_type = "merge-commit" if len(parents) >= 2 else "fast-forward"
    return {"merge_type": merge_type, "main_hash": main_hash, "parent_count": len(parents)}


def delete_merged_branch(repo_dir: Path | str, branch: str) -> list[str]:
    """Supprime une branche déjà fusionnée dans main et renvoie les branches restantes."""
    repo_path = _check_repo(repo_dir)
    branch = _check_name(branch)
    if branch == MAIN:
        raise ValueError("On ne supprime jamais main : c'est la version que lit la présidente.")
    if branch not in _list_branches(repo_path):
        raise ValueError(f"La branche {branch!r} n'existe pas : vérifie son nom avec git branch.")
    if branch == _current_branch(repo_path):
        raise ValueError(f"Tu es sur {branch!r} : bascule d'abord sur main pour la supprimer.")
    missing = _count_missing_in_main(repo_path, branch)
    if missing > 0:
        raise ValueError(f"La branche {branch!r} a {missing} commit(s) absent(s) de main : fusionne-la d'abord.")

    # -d (et jamais -D) : Git refuse lui-même si le travail n'est pas intégré.
    _run_git(repo_path, ["branch", "-d", branch])
    return _list_branches(repo_path)
