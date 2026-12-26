"""Solution de référence : remettre une branche à jour (rebase) et reprendre un commit (cherry-pick)."""

from __future__ import annotations

import subprocess
from pathlib import Path


def _run_git(repo_path: Path, args: list[str]) -> str:
    """Exécute une commande Git dans `repo_path` et renvoie sa sortie.

    Lève ValueError si Git répond par une erreur (code de retour non nul).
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
        raise ValueError(
            f"Erreur Git ({' '.join(args)}) : {result.stderr.strip() or result.stdout.strip()}"
        )
    return result.stdout.strip()


def _check_clean(repo_path: Path) -> None:
    """Lève ValueError si un fichier suivi est modifié sans être dans un commit.

    Les fichiers non suivis (lignes « ?? » de git status --porcelain) ne bloquent pas.
    """
    status = _run_git(repo_path, ["status", "--porcelain"])
    for line in status.splitlines():
        if line and not line.startswith("??"):
            raise ValueError(
                "Ton dossier de travail n'est pas propre : fais un commit ou mets "
                f"ta modification de côté avant de continuer ({line.strip()})."
            )


def rebase_on_main(repo_dir: Path | str, branch: str) -> dict[str, object]:
    """Rejoue les commits de `branch` au bout de `main` avec git rebase.

    Renvoie {"old_tip": ..., "new_tip": ..., "replayed": ...}.
    """
    repo_path = Path(repo_dir)

    # Le piège du sens : on rebase sa branche sur main, jamais main elle-même.
    if branch == "main":
        raise ValueError("On ne rebase pas main : place-toi sur ta branche et nomme main.")

    # La branche doit exister (Git répond par une erreur sinon).
    _run_git(repo_path, ["rev-parse", "--verify", f"refs/heads/{branch}"])

    # On vérifie avant de bouger : si le dossier n'est pas propre, rien ne change.
    _check_clean(repo_path)

    # Pour rebaser, on se place sur SA branche, puis on nomme main.
    _run_git(repo_path, ["switch", branch])
    old_tip = _run_git(repo_path, ["rev-parse", "HEAD"])

    try:
        _run_git(repo_path, ["rebase", "main"])
    except ValueError:
        # Conflit : on renonce, la branche retrouve ses commits d'origine.
        _run_git(repo_path, ["rebase", "--abort"])
        raise ValueError(
            f"Conflit pendant le rebase de {branch} sur main : rebase annulé, "
            "la branche est revenue comme avant."
        ) from None

    new_tip = _run_git(repo_path, ["rev-parse", "HEAD"])
    # Les commits de la branche qui sont maintenant au-dessus de main.
    replayed = int(_run_git(repo_path, ["rev-list", "--count", f"main..{branch}"]))

    return {"old_tip": old_tip, "new_tip": new_tip, "replayed": replayed}


def pick_commit(
    repo_dir: Path | str,
    commit: str,
    target_branch: str,
    trace: bool = False,
) -> str:
    """Reprend le seul commit `commit` sur `target_branch` avec git cherry-pick.

    Avec trace=True, ajoute l'option -x (trace du commit d'origine dans le message).
    Renvoie le hash complet du nouveau commit.
    """
    repo_path = Path(repo_dir)

    # On vérifie tout avant de bouger : branche, commit, dossier propre.
    _run_git(repo_path, ["rev-parse", "--verify", f"refs/heads/{target_branch}"])
    commit_hash = _run_git(repo_path, ["rev-parse", "--verify", f"{commit}^{{commit}}"])
    _check_clean(repo_path)

    # On se place sur la branche qui reçoit.
    _run_git(repo_path, ["switch", target_branch])

    args = ["cherry-pick"]
    if trace:
        args.append("-x")
    args.append(commit_hash)

    try:
        _run_git(repo_path, args)
    except ValueError:
        # Conflit ou changement déjà présent : on revient à l'état d'avant.
        _run_git(repo_path, ["cherry-pick", "--abort"])
        raise ValueError(
            f"Le commit {commit} ne s'applique pas sur {target_branch} : "
            "cherry-pick annulé, la branche n'a pas bougé."
        ) from None

    return _run_git(repo_path, ["rev-parse", "HEAD"])
