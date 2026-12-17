"""Calculs d'entrepôt, tirage qualité et statistiques de ventes à Abidjan."""

from __future__ import annotations

import math
import random
import statistics


def compute_crate_plan(total_kg: float, crate_capacity_kg: float) -> dict[str, int]:
    """Calcule le nombre de caisses nécessaires et de caisses pleines."""
    if total_kg < 0:
        raise ValueError("La masse totale doit être positive ou nulle.")
    if crate_capacity_kg <= 0:
        raise ValueError("La capacité d'une caisse doit être strictement positive.")

    ratio = total_kg / crate_capacity_kg
    return {
        "needed_crates": math.ceil(ratio),
        "full_crates": math.floor(ratio),
    }


def draw_inspection_sample(
    crates: list[str], sample_size: int, seed: int
) -> list[str]:
    """Tire sans remise un échantillon reproductible de caisses à inspecter."""
    if sample_size < 0 or sample_size > len(crates):
        raise ValueError(
            "La taille de l'échantillon doit être comprise entre 0 et le nombre de caisses."
        )
    # Fixe la graine pour rendre le tirage reproductible
    random.seed(seed)
    return random.sample(crates, k=sample_size)


def summarize_sales(amounts: list[int | float]) -> dict[str, object]:
    """Calcule les indicateurs statistiques d'une série de ventes."""
    if not amounts:
        raise ValueError("La liste des montants ne peut pas être vide.")

    # stdev() exige au moins deux valeurs pour diviser par N - 1
    sample_stdev = round(statistics.stdev(amounts), 2) if len(amounts) >= 2 else None
    return {
        "mean": round(statistics.mean(amounts), 2),
        "median": float(statistics.median(amounts)),
        "modes": statistics.multimode(amounts),
        "stdev": sample_stdev,
        "pstdev": round(statistics.pstdev(amounts), 2),
    }


def totals_match(
    computed: float, expected: float, abs_tol: float = 1e-09
) -> bool:
    """Compare deux montants flottants, y compris autour de zéro."""
    return math.isclose(computed, expected, abs_tol=abs_tol)
