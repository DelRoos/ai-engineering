"""Exercice : alias bash et fichier ~/.bashrc.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/12-alias-et-bashrc
"""

from __future__ import annotations

from pathlib import Path


def parse_alias_definition(line: str) -> tuple[str, str]:
    """Analyse une ligne `alias nom='commande'` et renvoie `(nom, commande)`."""
    raise NotImplementedError(
        "À toi de jouer : vérifie le préfixe 'alias ', l'absence d'espace autour de '=', et extrais (nom, commande)."
    )


def expand_alias_command(command_line: str, aliases: dict[str, str]) -> str:
    """Développe un alias sur le premier mot d'une commande simple (ou `\\cmd` pour contourner)."""
    raise NotImplementedError(
        "À toi de jouer : remplace le premier mot s'il est dans aliases, sauf s'il commence par '\\'."
    )


def upsert_bashrc_alias(bashrc_path: Path, name: str, command: str) -> str:
    """Ajoute ou met à jour `alias name='command'` dans `bashrc_path` avec guillemets simples."""
    raise NotImplementedError(
        "À toi de jouer : mets à jour ou ajoute la ligne alias name='command' sans perdre le reste du fichier."
    )
