"""Validation de références, extraction de SMS et facturation exacte avec Decimal et re."""

from __future__ import annotations

import re
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

ORDER_REF_PATTERN = re.compile(r"CMD-\d{4}")
PAYMENT_REF_PATTERN = re.compile(r"REF-(\w+)")
PAYMENT_AMOUNT_PATTERN = re.compile(r"(\d+(?:\.\d+)?)\s*FCFA")


def is_valid_order_ref(ref: str) -> bool:
    """Vérifie qu'une référence respecte exactement le format CMD-XXXX."""
    return ORDER_REF_PATTERN.fullmatch(ref) is not None


def extract_payment_info(sms: str) -> dict[str, str] | None:
    """Extrait la référence (après REF-) et le montant en FCFA d'un SMS."""
    ref_match = PAYMENT_REF_PATTERN.search(sms)
    amount_match = PAYMENT_AMOUNT_PATTERN.search(sms)
    if ref_match is None or amount_match is None:
        return None
    return {
        "reference": ref_match.group(1),
        "amount": amount_match.group(1),
    }


def normalize_sms_spaces(text: str) -> str:
    """Remplace les suites d'espaces par un espace simple et supprime les bords."""
    return re.sub(r"\s+", " ", text).strip()


def compute_net_total(
    unit_price: str, quantity: int, discount_rate: str, tax_rate: str
) -> Decimal:
    """Calcule le total TTC exact après remise, arrondi à 2 décimales (ROUND_HALF_UP)."""
    if quantity < 0:
        raise ValueError("La quantité doit être positive ou nulle.")

    try:
        price = Decimal(unit_price)
        discount = Decimal(discount_rate)
        tax = Decimal(tax_rate)
    except InvalidOperation as exc:
        raise ValueError("Prix ou taux décimal invalide.") from exc

    if discount < Decimal(0) or discount >= Decimal(1):
        raise ValueError("Le taux de remise doit être compris entre 0 inclus et 1 exclu.")
    if tax < Decimal(0):
        raise ValueError("Le taux de taxe doit être positif ou nul.")

    subtotal = price * quantity
    after_discount = subtotal * (Decimal(1) - discount)
    total = after_discount * (Decimal(1) + tax)
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
