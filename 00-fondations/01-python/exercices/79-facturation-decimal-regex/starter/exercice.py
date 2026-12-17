"""Validation de références, extraction de SMS et facturation exacte avec Decimal et re."""

from __future__ import annotations

from decimal import Decimal


def is_valid_order_ref(ref: str) -> bool:
    """Vérifie qu'une référence respecte exactement le format CMD-XXXX."""
    raise NotImplementedError("À toi de jouer : valide la référence avec re.fullmatch.")


def extract_payment_info(sms: str) -> dict[str, str] | None:
    """Extrait la référence (après REF-) et le montant en FCFA d'un SMS."""
    raise NotImplementedError("À toi de jouer : extrais référence et montant avec re.search.")


def normalize_sms_spaces(text: str) -> str:
    """Remplace les suites d'espaces par un espace simple et supprime les bords."""
    raise NotImplementedError("À toi de jouer : nettoie les espaces avec re.sub.")


def compute_net_total(
    unit_price: str, quantity: int, discount_rate: str, tax_rate: str
) -> Decimal:
    """Calcule le total TTC exact après remise, arrondi à 2 décimales (ROUND_HALF_UP)."""
    raise NotImplementedError("À toi de jouer : calcule le total exact avec Decimal et quantize.")
