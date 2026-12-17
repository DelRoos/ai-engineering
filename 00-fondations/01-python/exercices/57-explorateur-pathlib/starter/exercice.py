"""Exercice : exploration et fusion de fichiers avec pathlib.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/57-explorateur-pathlib
"""

from pathlib import Path


def list_txt_stems(root_dir: str | Path) -> list[str]:
    """Renvoie la liste triée des noms sans extension des fichiers .txt trouvés récursivement."""
    raise NotImplementedError("À toi de jouer : utilise Path(root_dir).rglob('*.txt') et .stem.")


def merge_txt_files(root_dir: str | Path, output_file: str | Path) -> int:
    """Fusionne les fichiers .txt non vides de root_dir dans output_file (UTF-8)."""
    raise NotImplementedError("À toi de jouer : lis avec .read_text(), crée le parent et écris avec .write_text().")
