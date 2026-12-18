"""Interface en ligne de commande pour analyser des ventes avec argparse."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    """Construit le parseur d'arguments pour l'outil d'analyse des ventes."""
    parser = argparse.ArgumentParser(
        description="Analyse les ventes quotidiennes d'un point de vente."
    )
    parser.add_argument(
        "input_file",
        help="Chemin du fichier de ventes à analyser.",
    )
    parser.add_argument(
        "--min-amount",
        type=int,
        default=0,
        help="Montant minimal des ventes à retenir (0 par défaut).",
    )
    parser.add_argument(
        "--currency",
        default="FCFA",
        choices=["FCFA", "XOF", "XAF"],
        help="Devise utilisée pour l'affichage (FCFA par défaut).",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Active le mode d'affichage détaillé.",
    )
    return parser


def parse_args(argv: list[str] | None = None) -> dict[str, object]:
    """Analyse les arguments CLI et renvoie un dictionnaire de configuration."""
    parser = build_parser()
    namespace = parser.parse_args(argv)
    if namespace.min_amount < 0:
        raise ValueError("Le montant minimal ne peut pas être négatif.")
    return {
        "input_file": namespace.input_file,
        "min_amount": namespace.min_amount,
        "currency": namespace.currency,
        "verbose": namespace.verbose,
    }


def format_command_summary(config: dict[str, object]) -> str:
    """Formate une phrase récapitulative à partir de la configuration."""
    mode = "détaillé" if config["verbose"] else "simple"
    return (
        f"Analyse de {config['input_file']} "
        f"(seuil : {config['min_amount']} {config['currency']}, mode {mode})"
    )
