"""Tests de l'exercice « Vérifier une zone et un code promo avec in »."""

from exercice import check_promo_code, is_delivery_zone


def test_is_delivery_zone_valide():
    for district in ("  Médina ", "OUAKAM", "parcelles", "Plateau"):
        result = is_delivery_zone(district)
        assert result is True, (
            f"Pour {district!r}, le quartier est desservi : attendu True, obtenu {result!r}."
        )


def test_is_delivery_zone_hors_zone():
    for district in ("Pikine", "san", ""):
        result = is_delivery_zone(district)
        assert result is False, (
            f"Pour {district!r}, le quartier n'est pas dans la liste : attendu False, obtenu {result!r}."
        )


def test_check_promo_code_vip():
    assert check_promo_code("  vip200 ") == "remise 20%", (
        "Un code contenant 'VIP' d'exactement 6 caractères doit donner 'remise 20%'."
    )
    assert check_promo_code("CLIENT_VIP_1") == "remise 20%", (
        "Un code contenant 'VIP' d'au moins 6 caractères doit donner 'remise 20%'."
    )


def test_check_promo_code_vip_trop_court():
    result = check_promo_code("VIP20")
    assert result == "aucune remise", (
        f"Pour 'VIP20' (5 caractères < 6), attendu 'aucune remise', obtenu {result!r}."
    )


def test_check_promo_code_dakar_ou_tabaski():
    assert check_promo_code("dakar10") == "remise 10%", (
        "Un code contenant 'DAKAR' doit donner 'remise 10%'."
    )
    assert check_promo_code("  fete_tabaski ") == "remise 10%", (
        "Un code contenant 'TABASKI' doit donner 'remise 10%'."
    )


def test_check_promo_code_inconnu():
    result = check_promo_code("PROMO5")
    assert result == "aucune remise", (
        f"Pour 'PROMO5', attendu 'aucune remise', obtenu {result!r}."
    )
