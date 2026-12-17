"""Tests de l'exercice « SMS Mobile Money et facturation exacte »."""

from decimal import Decimal

import pytest
from exercice import (
    compute_net_total,
    extract_payment_info,
    is_valid_order_ref,
    normalize_sms_spaces,
)


def test_is_valid_order_ref():
    assert is_valid_order_ref("CMD-9182") is True, (
        "CMD-9182 doit être reconnu comme une référence valide."
    )
    assert is_valid_order_ref("CMD-918") is False, (
        "CMD-918 n'a que 3 chiffres et doit être refusé."
    )
    assert is_valid_order_ref("CMD-91820") is False, (
        "CMD-91820 a 5 chiffres et doit être refusé."
    )
    assert is_valid_order_ref("Ref: CMD-9182") is False, (
        "Une chaîne avec du texte avant CMD-9182 doit être refusée par fullmatch."
    )
    assert is_valid_order_ref("CMD-9182\n") is False, (
        "Un saut de ligne final doit être refusé par fullmatch."
    )


def test_extract_payment_info():
    sms = "Paiement recu de Awa | REF-SN407 | Total: 7500 FCFA merci"
    assert extract_payment_info(sms) == {
        "reference": "SN407",
        "amount": "7500",
    }, "Extraction attendue : reference='SN407' et amount='7500'."

    sms_decimal = "Transfert 1250.50 FCFA confirme REF-CI_88"
    assert extract_payment_info(sms_decimal) == {
        "reference": "CI_88",
        "amount": "1250.50",
    }, "Un montant décimal et un underscore dans REF- doivent être extraits."

    assert extract_payment_info("REF-AB12 sans montant") is None, (
        "Sans montant en FCFA, extract_payment_info doit renvoyer None."
    )
    assert extract_payment_info("Montant 3000 FCFA sans code") is None, (
        "Sans REF-, extract_payment_info doit renvoyer None."
    )


def test_normalize_sms_spaces():
    raw = "  Client   Moussa\t\ta   paye\n 4500   FCFA  "
    assert normalize_sms_spaces(raw) == "Client Moussa a paye 4500 FCFA", (
        "Les suites d'espaces, tabulations et retours ligne doivent devenir un seul espace."
    )
    assert normalize_sms_spaces("   ") == "", (
        "Une chaîne composée uniquement d'espaces doit devenir vide."
    )


def test_compute_net_total_et_arrondi():
    # 3 * 1.10 = 3.30 ; pas de remise ; pas de taxe -> exactement 3.30 (pas 3.3000000000000003)
    exact = compute_net_total("1.10", 3, "0", "0")
    assert exact == Decimal("3.30") and isinstance(exact, Decimal), (
        f"3 * 1.10 doit valoir exactement Decimal('3.30'), obtenu {exact!r}."
    )

    # 12.25 * (1 - 0.90) = 1.225 -> ROUND_HALF_UP => 1.23 (et non 1.22 avec ROUND_HALF_EVEN)
    rounded_up = compute_net_total("12.25", 1, "0.90", "0")
    assert rounded_up == Decimal("1.23"), (
        f"1.225 arrondi avec ROUND_HALF_UP doit donner Decimal('1.23'), obtenu {rounded_up!r}."
    )

    # 1000 * 2 = 2000 ; remise 15% -> 1700 ; taxe 18% -> 2006.00
    with_discount = compute_net_total("1000", 2, "0.15", "0.18")
    assert with_discount == Decimal("2006.00"), (
        f"Total attendu Decimal('2006.00'), obtenu {with_discount!r}."
    )

    assert compute_net_total("500", 0, "0.10", "0.18") == Decimal("0.00"), (
        "Une quantité de 0 doit donner Decimal('0.00')."
    )


def test_compute_net_total_erreurs():
    with pytest.raises(ValueError):
        compute_net_total("500", -1, "0", "0")
    with pytest.raises(ValueError):
        compute_net_total("cinq_cents", 2, "0", "0")
    with pytest.raises(ValueError):
        compute_net_total("500", 2, "abc", "0")
    with pytest.raises(ValueError):
        compute_net_total("500", 2, "0", "xyz")
    with pytest.raises(ValueError):
        compute_net_total("500", 2, "-0.1", "0")
    with pytest.raises(ValueError):
        compute_net_total("500", 2, "1.0", "0")
    with pytest.raises(ValueError):
        compute_net_total("500", 2, "0", "-0.05")
