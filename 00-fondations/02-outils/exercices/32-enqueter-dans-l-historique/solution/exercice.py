"""Solution de référence : enquêter dans l'historique avec git blame, git log -S et git show."""

from __future__ import annotations

import subprocess
from pathlib import Path

# Le hash que git blame donne à une ligne pas encore enregistrée dans un commit.
NOT_COMMITTED = "0" * 40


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


def who_wrote_line(
    repo_dir: Path | str,
    path: str,
    line_number: int,
    ignore_whitespace: bool = False,
) -> dict[str, str]:
    """Dit quel commit a modifié en dernier la ligne `line_number` du fichier `path`.

    Avec ignore_whitespace=True, ajoute l'option -w (les changements d'espaces ne comptent pas).
    Renvoie {"commit": hash complet, "author": nom de l'auteur, "summary": titre du message}.
    """
    repo_path = Path(repo_dir)

    # Une seule ligne (-L n,n), au format stable pour les programmes (--porcelain).
    args = ["blame", "--porcelain", "-L", f"{line_number},{line_number}"]
    if ignore_whitespace:
        args.append("-w")
    args += ["--", path]
    # Fichier inconnu, ligne trop loin, dossier hors dépôt : Git refuse, _run_git lève ValueError.
    output = _run_git(repo_path, args)

    lines = output.splitlines()
    # Première ligne : le hash complet, puis des numéros de ligne.
    commit = lines[0].split()[0]
    if commit == NOT_COMMITTED:
        raise ValueError(
            f"La ligne {line_number} de {path} est modifiée sur le disque mais pas encore "
            "dans un commit : fais d'abord un commit, ou annule ta modification."
        )

    author = ""
    summary = ""
    for line in lines[1:]:
        # Le contenu de la ligne commence par une tabulation : il ne peut pas être confondu.
        if line.startswith("author "):
            author = line[len("author ") :]
        elif line.startswith("summary "):
            summary = line[len("summary ") :]

    return {"commit": commit, "author": author, "summary": summary}


def commits_touching_text(
    repo_dir: Path | str,
    text: str,
    path: str | None = None,
) -> list[str]:
    """Liste les commits qui ajoutent ou retirent `text` (git log -S), du plus récent au plus ancien.

    Avec `path`, ne garde que les commits qui changent ce fichier.
    Renvoie la liste des hash complets ; une liste vide si aucun commit ne correspond.
    """
    repo_path = Path(repo_dir)

    # -S (la pickaxe) : le nombre d'apparitions du texte change dans le commit.
    # --format=%H : une ligne par commit, avec le hash complet.
    # Un texte vide est refusé par Git lui-même : _run_git lève ValueError.
    args = ["log", "-S", text, "--format=%H"]
    if path is not None:
        # Les deux tirets séparent le chemin des options, même pour un fichier disparu.
        args += ["--", path]

    return _run_git(repo_path, args).splitlines()


def file_at_commit(repo_dir: Path | str, commit: str, path: str) -> str:
    """Renvoie le contenu du fichier `path` tel qu'il était dans le commit `commit`.

    Le contenu est celui que renvoie _run_git : sans le saut de ligne final.
    Ne touche à aucun fichier du dossier de travail.
    """
    repo_path = Path(repo_dir)

    # Sans commit, « :fichier » lirait la staging area ; sans chemin, Git listerait un dossier.
    if not commit or not path:
        raise ValueError("Donne un commit et un chemin de fichier, tous les deux non vides.")

    # Deux-points, sans espace : le fichier tel qu'il est rangé dans ce commit.
    # Commit inconnu ou fichier absent de ce commit : Git refuse, _run_git lève ValueError.
    return _run_git(repo_path, ["show", f"{commit}:{path}"])
