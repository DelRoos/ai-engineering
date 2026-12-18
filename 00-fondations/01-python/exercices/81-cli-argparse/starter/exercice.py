"""Interface en ligne de commande pour analyser des ventes avec argparse."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    """Construit le parseur d'arguments pour l'outil d'analyse des ventes."""
    raise NotImplementedError(
        "À toi de jouer : crée un ArgumentParser avec input_file, --min-amount, --currency et --verbose."
    )


def parse_args(argv: list[str] | None = None) -> dict[str, object]:
    """Analyse les arguments CLI et renvoie un dictionnaire de configuration."""
    raise NotImplementedError(
        "À toi de jouer : utilise build_parser().parse_args(argv) et valide min_amount."
    )


def format_command_summary(config: dict[str, object]) -> str:
    """Formate une phrase récapitulative à partir de la configuration."""
    raise NotImplementedError(
        "À toi de jouer : formate la chaîne récapitulative de la commande."
    )
