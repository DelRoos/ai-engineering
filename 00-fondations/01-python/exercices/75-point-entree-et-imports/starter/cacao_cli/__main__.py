"""Point d'entrée en ligne de commande pour le paquet cacao_cli."""

from __future__ import annotations

from .core import build_cli_report  # noqa: F401


def main(argv: list[str] | None = None) -> int:
    """Exécute la commande CLI et renvoie un code de sortie."""
    raise NotImplementedError("À toi de jouer : gère les arguments et appelle build_cli_report.")


if __name__ == "__main__":
    raise SystemExit(main())
