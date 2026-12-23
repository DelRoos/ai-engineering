"""Exercice : paquets apt/pip, sudo et résolution dans $PATH.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/11-paquets-et-path
"""

from __future__ import annotations


def resolve_command_in_path(
    command: str,
    path_env: str,
    executables_by_dir: dict[str, set[str] | list[str]],
) -> dict[str, object]:
    """Simule la recherche d'une commande dans `$PATH` (de gauche à droite)."""
    raise NotImplementedError(
        "À toi de jouer : gère les chemins directs avec '/' et la recherche gauche-droite dans path_env."
    )


def prepend_to_path(current_path: str, new_dir: str) -> str:
    """Ajoute `new_dir` en tête de `$PATH` sans écraser les dossiers existants."""
    raise NotImplementedError(
        "À toi de jouer : place new_dir en tête de current_path sans doublon ni segment vide."
    )


def diagnose_apt_command(command_line: str, index_updated: bool = True) -> dict[str, object]:
    """Diagnostique une commande `apt` ou `pip` (besoin de `sudo`, index à jour)."""
    raise NotImplementedError(
        "À toi de jouer : vérifie sudo, le gestionnaire (apt vs pip) et index_updated."
    )
