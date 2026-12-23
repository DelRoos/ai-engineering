"""Exercice : archives .tar.gz et .zip et extraction sécurisée.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/14-archives-tar-et-zip
"""

from __future__ import annotations

from pathlib import Path


def list_archive_members(archive_path: Path) -> list[str]:
    """Liste les chemins contenus dans une archive `.zip` ou `.tar.gz` sans l'extraire."""
    raise NotImplementedError(
        "À toi de jouer : inspecte le contenu d'un .zip ou .tar.gz avec zipfile/tarfile."
    )


def has_unsafe_paths(members: list[str]) -> list[str]:
    """Détecte les chemins dangereux (absolus ou contenant `..`) dans une liste de membres."""
    raise NotImplementedError(
        "À toi de jouer : repère les chemins absolus ('/', 'C:') et ceux contenant '..'."
    )


def create_tar_gz(source_dir: Path, output_path: Path) -> list[str]:
    """Crée une archive `.tar.gz` contenant `source_dir` et renvoie les membres archivés."""
    raise NotImplementedError(
        "À toi de jouer : archive source_dir avec tarfile.open(..., 'w:gz') et arcname=source_dir.name."
    )


def safe_extract_archive(archive_path: Path, target_dir: Path) -> list[str]:
    """Inspecte une archive et l'extrait dans `target_dir` uniquement si aucun chemin n'est suspect."""
    raise NotImplementedError(
        "À toi de jouer : liste et vérifie has_unsafe_paths avant d'extraire dans target_dir."
    )
