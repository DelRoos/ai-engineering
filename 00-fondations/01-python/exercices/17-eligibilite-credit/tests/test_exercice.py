"""Tests de l'exercice « Décider l'éligibilité au crédit »."""

from exercice import can_buy_on_credit, needs_manager_approval


def test_can_buy_on_credit_autorise():
    assert can_buy_on_credit(True, False, 1) is True, (
        "Un montant minimal de 1 FCFA doit être accepté pour un habitué sans dette."
    )
    assert can_buy_on_credit(True, False, 2500) is True, (
        "Un habitué sans dette pour 2500 FCFA doit pouvoir acheter à crédit."
    )
    assert can_buy_on_credit(True, False, 5000) is True, (
        "Le plafond de 5000 FCFA inclus doit être autorisé."
    )


def test_can_buy_on_credit_refuse_profil():
    assert can_buy_on_credit(False, False, 1500) is False, (
        "Un client non habitué ne doit pas obtenir de crédit."
    )
    assert can_buy_on_credit(True, True, 1500) is False, (
        "Un client avec une dette impayée ne doit pas obtenir de crédit."
    )


def test_can_buy_on_credit_bornes_montant():
    assert can_buy_on_credit(True, False, 0) is False, (
        "Un montant nul (0 FCFA) ne doit pas ouvrir un crédit."
    )
    assert can_buy_on_credit(True, False, -200) is False, (
        "Un montant négatif ne doit pas être accepté."
    )
    assert can_buy_on_credit(True, False, 5001) is False, (
        "Au-delà de 5000 FCFA (ex. 5001), le crédit doit être refusé."
    )


def test_needs_manager_approval_vip():
    assert needs_manager_approval(45000, True, True) is False, (
        "Un client VIP n'a jamais besoin de validation, même pour 45000 FCFA le week-end."
    )


def test_needs_manager_approval_semaine():
    assert needs_manager_approval(20000, False, False) is False, (
        "En semaine, exactement 20000 FCFA ne dépasse pas 20000 : pas de validation."
    )
    assert needs_manager_approval(20001, False, False) is True, (
        "En semaine, au-dessus de 20000 FCFA (20001), la validation est requise."
    )


def test_needs_manager_approval_weekend():
    assert needs_manager_approval(9999, True, False) is False, (
        "Le week-end, sous 10000 FCFA (9999), pas de validation requise."
    )
    assert needs_manager_approval(10000, True, False) is True, (
        "Le week-end, à partir de 10000 FCFA inclus, la validation est requise."
    )
