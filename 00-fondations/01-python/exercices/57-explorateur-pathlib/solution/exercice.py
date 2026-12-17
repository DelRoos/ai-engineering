"""Solution de référence : exploration et fusion de fichiers avec pathlib.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from pathlib import Path


def list_txt_stems(root_dir: str | Path) -> list[str]:
    """Renvoie la liste triée des noms sans extension des fichiers .txt trouvés récursivement."""
    root = Path(root_dir)
    stems = [path.stem for path in root.rglob("*.txt") if path.is_file()]
    return sorted(stems)


def merge_txt_files(root_dir: str | Path, output_file: str | Path) -> int:
    """Fusionne les fichiers .txt non vides de root_dir dans output_file (UTF-8)."""
    root = Path(root_dir)
    txt_files = sorted(path for path in root.rglob("*.txt") if path.is_file())

    parts: list[str] = []
    for file_path in txt_files:
        # On lit en UTF-8 puis on ignore les fichiers vides.
        content = file_path.read_text(encoding="utf-8").strip()
        if content:
            parts.append(content)

    out_path = Path(output_file)
    # On crée les dossiers parents s'ils n'existent pas encore.
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text_to_write = "\n".join(parts) + "\n" if parts else ""
    out_path.write_text(text_to_write, encoding="utf-8")
    return len(parts)
