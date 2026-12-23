"""Solution de référence : archives .zip et .tar.gz et extraction sécurisée.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations

import tarfile
import zipfile
from pathlib import Path


def _archive_kind(archive_path: Path) -> str:
    """Détermine le format supporté ('zip' ou 'targz') d'après l'extension."""
    name = archive_path.name.lower()
    if name.endswith(".zip"):
        return "zip"
    if name.endswith((".tar.gz", ".tgz")):
        return "targz"
    raise ValueError(f"Format d'archive non supporté : {archive_path.name!r}.")


def list_archive_members(archive_path: Path) -> list[str]:
    """Liste les chemins contenus dans une archive `.zip` ou `.tar.gz` sans l'extraire."""
    if not archive_path.exists():
        raise FileNotFoundError(f"Archive introuvable : {archive_path}")

    kind = _archive_kind(archive_path)
    if kind == "zip":
        with zipfile.ZipFile(archive_path, "r") as zf:
            return sorted(zf.namelist())

    with tarfile.open(archive_path, "r:gz") as tf:
        return sorted(member.name for member in tf.getmembers())


def has_unsafe_paths(members: list[str]) -> list[str]:
    """Détecte les chemins dangereux (absolus ou contenant `..`) dans une liste de membres."""
    unsafe: list[str] = []
    for member in members:
        normalized = member.replace("\\", "/")
        is_abs = normalized.startswith("/") or (len(normalized) >= 2 and normalized[1] == ":")
        has_parent = ".." in normalized.split("/")
        if is_abs or has_parent:
            unsafe.append(member)
    return unsafe


def create_tar_gz(source_dir: Path, output_path: Path) -> list[str]:
    """Crée une archive `.tar.gz` contenant `source_dir` et renvoie les membres archivés."""
    if not source_dir.is_dir():
        raise ValueError(f"Le dossier source n'existe pas : {source_dir}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with tarfile.open(output_path, "w:gz") as tf:
        tf.add(source_dir, arcname=source_dir.name)

    return list_archive_members(output_path)


def safe_extract_archive(archive_path: Path, target_dir: Path) -> list[str]:
    """Inspecte une archive et l'extrait dans `target_dir` uniquement si aucun chemin n'est suspect."""
    members = list_archive_members(archive_path)
    unsafe = has_unsafe_paths(members)
    if unsafe:
        raise ValueError(f"Chemins dangereux détectés avant extraction : {unsafe}")

    target_dir.mkdir(parents=True, exist_ok=True)
    kind = _archive_kind(archive_path)
    if kind == "zip":
        with zipfile.ZipFile(archive_path, "r") as zf:
            zf.extractall(target_dir)
    else:
        with tarfile.open(archive_path, "r:gz") as tf:
            tf.extractall(target_dir, filter="data")

    return members
