"""Vérification de style PEP 8 et nettoyage de mise en forme façon ruff."""

from __future__ import annotations


def check_line_lengths(source: str, max_length: int = 88) -> list[int]:
    """Renvoie les numéros (1-indexés) des lignes dépassant max_length caractères."""
    raise NotImplementedError(
        "À toi de jouer : repère les lignes dont la longueur dépasse max_length."
    )


def find_trailing_whitespace(source: str) -> list[int]:
    """Renvoie les numéros (1-indexés) des lignes finissant par un espace ou une tabulation."""
    raise NotImplementedError(
        "À toi de jouer : repère les lignes terminées par ' ' ou '\\t'."
    )


def clean_whitespace(source: str) -> str:
    """Supprime les espaces en fin de ligne, convertit les tabulations initiales et ajoute '\\n'."""
    raise NotImplementedError(
        "À toi de jouer : nettoie chaque ligne et termine le fichier par un saut de ligne."
    )


def check_pep8_names(names: list[str]) -> dict[str, list[str]]:
    """Classe une liste de noms selon les conventions snake_case, PascalCase ou invalide."""
    raise NotImplementedError(
        "À toi de jouer : classe chaque nom dans snake_case, pascal_case ou invalid."
    )
