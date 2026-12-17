"""Configuration par environnement, arguments CLI et flux système avec os et sys."""

from __future__ import annotations

import os
import sys


def read_env_setting(name: str, default: str = "test") -> str:
    """Lit une variable d'environnement avec os.getenv et renvoie default si vide."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("Le nom de la variable d'environnement ne peut pas être vide.")
    value = os.getenv(cleaned_name, "").strip()
    return value if value else default


def parse_cli_args(argv: list[str]) -> tuple[str, int]:
    """Extrait (fichier, limite) depuis une liste de type sys.argv."""
    if len(argv) < 3:
        raise ValueError("Usage attendu : <script> <fichier.csv> <limite>")

    filename = argv[1].strip()
    if not filename:
        raise ValueError("Le nom de fichier ne peut pas être vide.")

    try:
        limit = int(argv[2])
    except ValueError as exc:
        raise ValueError("La limite doit être un entier.") from exc

    if limit <= 0:
        raise ValueError("La limite doit être strictement positive.")

    return (filename, limit)


def inspect_runtime() -> dict[str, object]:
    """Renvoie les informations système utiles pour le diagnostic d'un script."""
    return {
        "cwd": os.getcwd(),
        "os_name": os.name,
        "platform": sys.platform,
        "python_ok": sys.version_info >= (3, 11),
    }


def require_valid_args(argv: list[str]) -> tuple[str, int]:
    """Valide argv, affiche les erreurs sur sys.stderr et quitte avec sys.exit(1)."""
    try:
        return parse_cli_args(argv)
    except ValueError as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        sys.exit(1)
