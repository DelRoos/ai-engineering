"""Exercice : se repérer dans les dossiers et fichiers cachés.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/01-se-reperer-et-chemins
"""

from __future__ import annotations


def resolve_cd(
    current_dir: str,
    old_dir: str | None,
    target: str,
    home: str = "/home/awa",
) -> tuple[str, str]:
    """Simule la commande `cd` et renvoie `(nouveau_dossier, ancien_dossier)`."""
    raise NotImplementedError(
        "À toi de jouer : gère les cas '-', '~', '~/', chemin absolu ou relatif avec '.' et '..'."
    )


def list_visible_entries(
    entries: list[str],
    show_all: bool = False,
    almost_all: bool = False,
) -> list[str]:
    """Filtre et trie une liste d'entrées selon `ls`, `ls -a` ou `ls -A`."""
    raise NotImplementedError(
        "À toi de jouer : filtre les noms commençant par '.' selon show_all et almost_all, puis trie."
    )
