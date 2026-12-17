"""Calculs d'entrepôt, tirage qualité et statistiques de ventes à Abidjan."""

from __future__ import annotations


def compute_crate_plan(total_kg: float, crate_capacity_kg: float) -> dict[str, int]:
    """Calcule le nombre de caisses nécessaires et de caisses pleines."""
    raise NotImplementedError("À toi de jouer : calcule les caisses avec math.ceil et math.floor.")


def draw_inspection_sample(
    crates: list[str], sample_size: int, seed: int
) -> list[str]:
    """Tire sans remise un échantillon reproductible de caisses à inspecter."""
    raise NotImplementedError("À toi de jouer : tire l'échantillon avec random.seed et random.sample.")


def summarize_sales(amounts: list[int | float]) -> dict[str, object]:
    """Calcule les indicateurs statistiques d'une série de ventes."""
    raise NotImplementedError("À toi de jouer : résume la série avec le module statistics.")


def totals_match(
    computed: float, expected: float, abs_tol: float = 1e-09
) -> bool:
    """Compare deux montants flottants, y compris autour de zéro."""
    raise NotImplementedError("À toi de jouer : compare les totaux avec math.isclose.")
