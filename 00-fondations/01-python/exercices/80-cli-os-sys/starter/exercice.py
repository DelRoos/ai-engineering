"""Configuration par environnement, arguments CLI et flux système avec os et sys."""

from __future__ import annotations


def read_env_setting(name: str, default: str = "test") -> str:
    """Lit une variable d'environnement avec os.getenv et renvoie default si vide."""
    raise NotImplementedError("À toi de jouer : lis la variable avec os.getenv.")


def parse_cli_args(argv: list[str]) -> tuple[str, int]:
    """Extrait (fichier, limite) depuis une liste de type sys.argv."""
    raise NotImplementedError("À toi de jouer : valide argv[1] et argv[2].")


def inspect_runtime() -> dict[str, object]:
    """Renvoie les informations système utiles pour le diagnostic d'un script."""
    raise NotImplementedError("À toi de jouer : inspecte os.getcwd, os.name, sys.platform et sys.version_info.")


def require_valid_args(argv: list[str]) -> tuple[str, int]:
    """Valide argv, affiche les erreurs sur sys.stderr et quitte avec sys.exit(1)."""
    raise NotImplementedError("À toi de jouer : écris l'erreur sur sys.stderr et appelle sys.exit(1).")
