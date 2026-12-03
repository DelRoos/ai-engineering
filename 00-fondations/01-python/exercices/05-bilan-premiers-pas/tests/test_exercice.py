"""Tests de l'exercice « Bilan d'une livraison à Adjamé »."""

import pytest
from exercice import build_delivery_summary


def test_bilan_livraison_standard():
    result = build_delivery_summary("Bidon d'huile 5L", 6500, 4, 2000)
    expected = "Bidon d'huile 5L | 4 x 6500 FCFA - 2000 FCFA = 24000 FCFA"
    assert result == expected, (
        f"Pour ('Bidon d'huile 5L', 6500, 4, 2000), attendu {expected!r}, obtenu {result!r}. "
        "Vérifie le calcul (prix * quantité - transport) et le format exact."
    )


def test_bilan_sans_frais_transport():
    result = build_delivery_summary("Sac de mil 10kg", 4800, 3, 0)
    expected = "Sac de mil 10kg | 3 x 4800 FCFA - 0 FCFA = 14400 FCFA"
    assert result == expected, (
        f"Sans frais de transport, attendu {expected!r}, obtenu {result!r}."
    )


def test_bilan_quantite_nulle():
    result = build_delivery_summary("Carton de savon", 3500, 0, 0)
    expected = "Carton de savon | 0 x 3500 FCFA - 0 FCFA = 0 FCFA"
    assert result == expected, (
        f"Pour une quantité nulle, attendu {expected!r}, obtenu {result!r}."
    )


def test_refuse_nom_non_chaine():
    with pytest.raises(TypeError):
        build_delivery_summary(123, 6500, 4, 1000)  # type: ignore[arg-type]


def test_refuse_prix_non_entier_ou_booleen():
    with pytest.raises(TypeError):
        build_delivery_summary("Riz local", 6500.5, 4, 1000)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        build_delivery_summary("Riz local", True, 4, 1000)


def test_refuse_quantite_non_entier_ou_booleen():
    with pytest.raises(TypeError):
        build_delivery_summary("Riz local", 6500, "4", 1000)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        build_delivery_summary("Riz local", 6500, False, 1000)


def test_refuse_transport_non_entier_ou_booleen():
    with pytest.raises(TypeError):
        build_delivery_summary("Riz local", 6500, 4, 1000.0)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        build_delivery_summary("Riz local", 6500, 4, True)
