"""Exercice : organisation et archivage de dossiers avec os et shutil.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/58-organiser-dossiers-os-shutil
"""

from pathlib import Path


def organize_by_extension(
    source_dir: str | Path,
    target_dir: str | Path,
) -> dict[str, int]:
    """Trie les fichiers de source_dir par catégorie d'extension dans target_dir."""
    raise NotImplementedError("À toi de jouer : parcours source_dir avec os.listdir et copie avec shutil.copy2.")


def archive_and_clean(folder: str | Path, backup_dir: str | Path) -> int:
    """Copie folder vers backup_dir, supprime folder et renvoie le nombre de fichiers archivés."""
    raise NotImplementedError("À toi de jouer : utilise shutil.copytree, os.walk et shutil.rmtree.")
