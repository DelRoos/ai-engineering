"""Point d'entrée en ligne de commande pour le paquet cacao_cli."""

from __future__ import annotations

import sys

from .core import build_cli_report


def main(argv: list[str] | None = None) -> int:
    """Exécute la commande CLI et renvoie un code de sortie."""
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 3:
        print("Usage : python -m cacao_cli <producteur> <poids_kg> <prix_kg>", file=sys.stderr)
        return 1
    producer, weight_str, price_str = args
    try:
        weight_kg = float(weight_str)
        price_per_kg = int(price_str)
        report = build_cli_report(producer, weight_kg, price_per_kg)
    except ValueError as err:
        print(f"Erreur : {err}", file=sys.stderr)
        return 1
    print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
