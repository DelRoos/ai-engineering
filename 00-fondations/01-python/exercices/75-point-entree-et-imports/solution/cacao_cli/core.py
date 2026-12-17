"""Fonctions métier et chargement dynamique de modules locaux."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path
from types import ModuleType


def compute_harvest_value(weight_kg: float, price_per_kg: int) -> int:
    """Calcule la recette d'une récolte de cacao en FCFA."""
    if weight_kg <= 0.0:
        raise ValueError("Le poids doit être strictement positif.")
    if price_per_kg <= 0:
        raise ValueError("Le prix au kilogramme doit être strictement positif.")
    return round(weight_kg * price_per_kg)


def build_cli_report(producer: str, weight_kg: float, price_per_kg: int) -> str:
    """Construit la ligne de rapport pour un producteur."""
    cleaned_producer = producer.strip()
    if not cleaned_producer:
        raise ValueError("Le nom du producteur ne peut pas être vide.")
    total = compute_harvest_value(weight_kg, price_per_kg)
    return f"{cleaned_producer} : {weight_kg:.1f} kg -> {total} FCFA"


def load_plugin_from_dir(directory: Path | str, module_name: str) -> ModuleType:
    """Importe un module depuis un dossier externe sans polluer sys.path."""
    resolved = Path(directory).resolve()
    if not resolved.is_dir():
        raise FileNotFoundError(f"Dossier introuvable : {resolved}")
    cleaned_name = module_name.strip()
    if not cleaned_name:
        raise ValueError("Le nom du module ne peut pas être vide.")

    dir_str = str(resolved)
    added = dir_str not in sys.path
    if added:
        sys.path.insert(0, dir_str)
    try:
        return importlib.import_module(cleaned_name)
    finally:
        if added:
            sys.path.remove(dir_str)
