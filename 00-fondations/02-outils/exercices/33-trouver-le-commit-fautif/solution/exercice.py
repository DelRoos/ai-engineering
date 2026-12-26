"""Solution de référence : trouver le premier mauvais commit avec git bisect run."""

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


def find_first_bad_commit(
    repo_dir: Path | str,
    good: str,
    bad: str,
    test_script: Path | str,
) -> str:
    """Trouve le premier mauvais commit entre `good` et `bad` avec git bisect run.

    `test_script` est un script exécutable, placé hors du dépôt :
    code 0 si le commit est bon, 1 s'il est mauvais, 125 pour le sauter.
    Renvoie le hash complet du premier mauvais commit.
    Le dépôt est toujours laissé hors bisect, même en cas d'erreur.
    """
    repo_path = Path(repo_dir)

    # Git lance le script depuis le dossier du dépôt : on lui donne le chemin complet.
    script_path = Path(test_script).resolve()
    if not script_path.is_file():
        raise ValueError(f"Le script de test {test_script} n'existe pas.")

    # Les deux commits doivent exister (Git répond par une erreur sinon).
    _run_git(repo_path, ["rev-parse", "--verify", f"{good}^{{commit}}"])
    _run_git(repo_path, ["rev-parse", "--verify", f"{bad}^{{commit}}"])

    # Comme dans la leçon : git status -s ne doit rien afficher avant de commencer.
    status = _run_git(repo_path, ["status", "--porcelain"])
    if status:
        raise ValueError(
            "Ton working tree n'est pas propre : fais un commit ou mets ta "
            f"modification de côté avant de lancer la recherche ({status.splitlines()[0]})."
        )

    try:
        # git bisect start veut le mauvais commit d'abord, puis le bon.
        _run_git(repo_path, ["bisect", "start", bad, good])
        output = _run_git(repo_path, ["bisect", "run", str(script_path)])
    finally:
        # Qu'il y ait une erreur ou non, on ferme la session et on revient sur la branche.
        _run_git(repo_path, ["bisect", "reset"])

    # Git annonce « <hash> is the first bad commit » ; depuis Git 2.55, « bad » est entre guillemets.
    for line in output.splitlines():
        if line.endswith((" is the first bad commit", " is the first 'bad' commit")):
            return line.split()[0]

    raise ValueError(
        "Git n'a pas pu désigner un seul premier mauvais commit "
        "(trop de commits sautés avec le code 125 ?)."
    )
