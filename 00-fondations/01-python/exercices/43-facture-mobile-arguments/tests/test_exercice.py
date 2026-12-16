"""Tests de l'exercice « Facturation mobile money et arguments »."""

import pytest
from exercice import (
    build_transfer_label,
    compute_commission,
    total_with_fees,
)


def test_compute_commission_defaut_nommes_et_erreurs():
    # Avec les valeurs par défaut : 20000 * 0.015 = 300 (> 100)
    assert compute_commission(20000) == 300, (
        "Avec le taux par défaut (0.015), 20000 doit donner 300 de commission."
    )
    # Plancher par défaut de 100 FCFA (3000 * 0.015 = 45 < 100)
    assert compute_commission(3000) == 100, (
        "Avec 3000, la commission brute (45) est sous le minimum par défaut de 100."
    )
    # Arrondi : 10100 * 0.015 = 151.5 -> round(151.5) = 152
    assert compute_commission(10100) == 152, (
        "Pour 10100 à 0.015 (151.5), l'arrondi attendu est 152."
    )
    # Arguments nommés
    assert compute_commission(10000, rate=0.02, min_fee=250) == 250, (
        "Avec min_fee=250 et 10000 * 0.02 = 200, le minimum 250 doit s'appliquer."
    )
    assert compute_commission(5000, rate=0.0) == 100, (
        "Avec rate=0.0 et min_fee par défaut (100), la commission doit valoir 100."
    )
    assert compute_commission(1) == 100, (
        "Un montant de 1 FCFA est valide et doit renvoyer le minimum 100."
    )
    assert compute_commission(1000, rate=0.05, min_fee=0) == 50, (
        "Avec min_fee=0, la commission brute (50) doit être renvoyée."
    )
    with pytest.raises(ValueError):
        compute_commission(0)
    with pytest.raises(ValueError):
        compute_commission(-500)
    with pytest.raises(ValueError):
        compute_commission(1000, rate=-0.01)
    with pytest.raises(ValueError):
        compute_commission(1000, min_fee=-50)


def test_build_transfer_label_defaut_et_options():
    assert build_transfer_label("Koné", "Bamba") == "Koné -> Bamba (XOF)", (
        "Le libellé par défaut doit utiliser la devise XOF sans préfixe urgent."
    )
    assert build_transfer_label("Koné", "Bamba", urgent=True) == "[URGENT] Koné -> Bamba (XOF)", (
        "Avec urgent=True, le libellé doit commencer par '[URGENT] '."
    )
    assert build_transfer_label("Ngo", "Kamga", currency="XAF", urgent=False) == "Ngo -> Kamga (XAF)", (
        "La devise passée par nom (XAF) doit remplacer XOF."
    )


def test_total_with_fees_nominal_vide_et_erreurs():
    # 2000 -> 2000 + 100 = 2100 ; 20000 -> 20000 + 300 = 20300 ; total = 22400
    result = total_with_fees([2000, 20000])
    assert result == 22400, (
        f"Pour [2000, 20000] avec options par défaut, attendu 22400, obtenu {result!r}."
    )
    # Avec options nommées : 10000 * 0.05 = 500 -> 10500 ; 1000 * 0.05 = 50 -> min 200 -> 1200
    custom = total_with_fees([10000, 1000], rate=0.05, min_fee=200)
    assert custom == 11700, (
        f"Pour [10000, 1000] avec rate=0.05 et min_fee=200, attendu 11700, obtenu {custom!r}."
    )
    assert total_with_fees([1000], rate=0.0, min_fee=0) == 1000, (
        "Avec rate=0.0 et min_fee=0, aucune commission n'est ajoutée."
    )
    assert total_with_fees([1], rate=0.0, min_fee=100) == 101, (
        "Un montant de 1 FCFA dans la liste est valide et doit donner 101."
    )
    assert total_with_fees([]) == 0, (
        "Pour une liste vide, total_with_fees doit renvoyer 0."
    )
    with pytest.raises(ValueError):
        total_with_fees([1000, 0])
    with pytest.raises(ValueError):
        total_with_fees([], rate=-0.1)
    with pytest.raises(ValueError):
        total_with_fees([], min_fee=-1)
