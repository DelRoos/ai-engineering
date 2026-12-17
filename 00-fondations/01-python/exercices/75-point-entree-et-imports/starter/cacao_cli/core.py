"""Fonctions métier et chargement dynamique de modules locaux."""

from __future__ import annotations

from pathlib import Path
from types import ModuleType


def compute_harvest_value(weight_kg: float, price_per_kg: int) -> int:
    """Calcule la recette d'une récolte de cacao en FCFA."""
    raise NotImplementedError("À toi de jouer : calcule la recette de la récolte.")


def build_cli_report(producer: str, weight_kg: float, price_per_kg: int) -> str:
    """Construit la ligne de rapport pour un producteur."""
    raise NotImplementedError("À toi de jouer : construis le rapport texte.")


def load_plugin_from_dir(directory: Path | str, module_name: str) -> ModuleType:
    """Importe un module depuis un dossier externe sans polluer sys.path."""
    raise NotImplementedError("À toi de jouer : charge le module depuis directory.")
