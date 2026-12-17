"""Solution de référence : organisation et archivage de dossiers avec os et shutil.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

import os
import shutil
from pathlib import Path


def organize_by_extension(
    source_dir: str | Path,
    target_dir: str | Path,
) -> dict[str, int]:
    """Trie les fichiers de source_dir par catégorie d'extension dans target_dir."""
    counts: dict[str, int] = {}
    for name in os.listdir(source_dir):
        src_path = os.path.join(source_dir, name)
        # On ignore les sous-dossiers pour ne copier que les fichiers directs.
        if not os.path.isfile(src_path):
            continue

        _, ext = os.path.splitext(name)
        ext = ext.lower()
        if ext == ".csv":
            category = "tableaux"
        elif ext in {".txt", ".md"}:
            category = "textes"
        else:
            category = "autres"

        dest_folder = os.path.join(target_dir, category)
        os.makedirs(dest_folder, exist_ok=True)
        shutil.copy2(src_path, os.path.join(dest_folder, name))
        counts[category] = counts.get(category, 0) + 1

    return counts


def archive_and_clean(folder: str | Path, backup_dir: str | Path) -> int:
    """Copie folder vers backup_dir, supprime folder et renvoie le nombre de fichiers archivés."""
    if os.path.exists(backup_dir):
        shutil.rmtree(backup_dir)

    shutil.copytree(folder, backup_dir)
    archived_files = 0
    for _, _, files in os.walk(backup_dir):
        archived_files += len(files)

    shutil.rmtree(folder)
    return archived_files
