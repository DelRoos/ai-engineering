"""Vérification de style PEP 8 et nettoyage de mise en forme façon ruff."""

from __future__ import annotations

import re

_SNAKE_CASE_RE = re.compile(r"^[a-z_][a-z0-9_]*$")
_PASCAL_CASE_RE = re.compile(r"^[A-Z][A-Za-z0-9]*$")


def check_line_lengths(source: str, max_length: int = 88) -> list[int]:
    """Renvoie les numéros (1-indexés) des lignes dépassant max_length caractères."""
    if max_length <= 0:
        raise ValueError("La longueur maximale doit être strictement positive.")
    return [
        index
        for index, line in enumerate(source.splitlines(), start=1)
        if len(line) > max_length
    ]


def find_trailing_whitespace(source: str) -> list[int]:
    """Renvoie les numéros (1-indexés) des lignes finissant par un espace ou une tabulation."""
    return [
        index
        for index, line in enumerate(source.splitlines(), start=1)
        if line.endswith((" ", "\t"))
    ]


def clean_whitespace(source: str) -> str:
    """Supprime les espaces en fin de ligne, convertit les tabulations initiales et ajoute '\\n'."""
    if not source:
        return ""
    cleaned_lines: list[str] = []
    for raw_line in source.splitlines():
        line = raw_line.rstrip(" \t")
        leading_tabs = len(line) - len(line.lstrip("\t"))
        line = ("    " * leading_tabs) + line[leading_tabs:]
        cleaned_lines.append(line)
    return "\n".join(cleaned_lines) + "\n"


def check_pep8_names(names: list[str]) -> dict[str, list[str]]:
    """Classe une liste de noms selon les conventions snake_case, PascalCase ou invalide."""
    grouped: dict[str, list[str]] = {
        "snake_case": [],
        "pascal_case": [],
        "invalid": [],
    }
    for name in names:
        if _SNAKE_CASE_RE.fullmatch(name):
            grouped["snake_case"].append(name)
        elif _PASCAL_CASE_RE.fullmatch(name):
            grouped["pascal_case"].append(name)
        else:
            grouped["invalid"].append(name)
    return grouped
