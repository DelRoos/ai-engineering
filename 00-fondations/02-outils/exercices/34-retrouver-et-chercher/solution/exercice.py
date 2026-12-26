"""Solution de référence : retrouver un commit perdu (reflog) et chercher dans une version (git grep)."""

from __future__ import annotations

import subprocess
from pathlib import Path


def _run_git(repo_dir: Path | str, args: list[str]) -> subprocess.CompletedProcess:
    """Lance `git <args>` dans `repo_dir` et renvoie le résultat, sans lever d'erreur.

    Le résultat a trois attributs utiles : `returncode` (0 si Git a réussi),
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


def recover_commit(repo_dir: Path | str, message: str, new_branch: str) -> str:
    """Retrouve dans le reflog de HEAD le commit dont le titre vaut `message`.

    Crée la branche `new_branch` sur ce commit, sans changer de branche,
    et renvoie le hash complet du commit retrouvé.
    """
    # On refuse d'écraser une branche qui existe : rien ne doit bouger.
    existing = _run_git(repo_dir, ["branch", "--list", new_branch])
    if existing.stdout.strip():
        raise ValueError(f"La branche {new_branch} existe déjà : choisis un autre nom.")

    # Une ligne par entrée du reflog, la plus récente en haut : « <hash> <titre> ».
    # Si le reflog est illisible (dépôt sans commit), stdout est vide : rien n'est trouvé.
    reflog = _run_git(repo_dir, ["reflog", "--format=%H %s"])
    found = None
    for line in reflog.stdout.splitlines():
        commit_hash, _, subject = line.partition(" ")
        # Le titre doit être exactement le message cherché, pas seulement le contenir.
        if subject == message:
            found = commit_hash
            break  # la première trouvée est la plus récente

    if found is None:
        raise ValueError(f"Aucune entrée du reflog n'a pour titre {message!r}.")

    # On pose seulement une étiquette : ni switch, ni reset, ni suppression.
    created = _run_git(repo_dir, ["branch", new_branch, found])
    if created.returncode != 0:
        raise ValueError(
            f"Git refuse de créer la branche {new_branch!r} : {created.stderr.strip()}"
        )
    return found


def grep_in_version(
    repo_dir: Path | str, pattern: str, commit: str
) -> list[tuple[str, int, str]]:
    """Cherche `pattern` dans les fichiers de la version `commit` avec git grep -n.

    Renvoie une liste de triplets (fichier, numéro de ligne, texte), dans l'ordre de Git.
    Renvoie une liste vide si le motif n'apparaît nulle part dans cette version.
    """
    # Le commit doit exister. Sans cette vérification, un nom de fichier
    # serait pris pour un chemin et Git chercherait dans le disque.
    check = _run_git(repo_dir, ["rev-parse", "--verify", f"{commit}^{{commit}}"])
    if check.returncode != 0:
        raise ValueError(f"{commit!r} ne désigne aucun commit de ce dépôt.")

    result = _run_git(repo_dir, ["grep", "-n", pattern, commit])
    if result.returncode == 1:
        # Code 1 : git grep n'a rien trouvé. Ce n'est pas une erreur.
        return []
    if result.returncode != 0:
        raise ValueError(f"git grep a échoué : {result.stderr.strip()}")

    # Chaque ligne ressemble à « <commit>:<fichier>:<numéro>:<texte> ».
    prefix = f"{commit}:"
    matches = []
    for line in result.stdout.splitlines():
        rest = line.removeprefix(prefix)
        # Le texte peut contenir « : » : on ne coupe qu'aux deux premiers.
        path, line_number, text = rest.split(":", 2)
        matches.append((path, int(line_number), text))
    return matches
