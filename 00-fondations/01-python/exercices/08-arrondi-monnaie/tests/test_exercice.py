"""Tests de l'exercice « Écarts de caisse et arrondis »."""

from exercice import cash_gap, is_cash_balanced


def test_ecart_manquant_arrondi():
    result = cash_gap(100.0, 95.346)
    assert result == 4.65, (
        f"Entre 100.0 attendu et 95.346 compté, l'écart absolu arrondi à 2 décimales "
        f"doit être 4.65, obtenu {result}. Pense à abs() et round(..., 2)."
    )


def test_ecart_excedent_arrondi():
    result = cash_gap(50.0, 52.123)
    assert result == 2.12, (
        f"Entre 50.0 attendu et 52.123 compté, attendu 2.12, obtenu {result}."
    )


def test_ecart_nul():
    result = cash_gap(75.5, 75.5)
    assert result == 0.0, (
        f"Quand les montants sont identiques (75.5), l'écart doit être 0.0, obtenu {result}."
    )


def test_caisse_equilibree_flottants():
    total = 0.1 + 0.2
    assert is_cash_balanced(total, 0.3) is True, (
        "0.1 + 0.2 doit être reconnu comme égal à 0.3 après arrondi."
    )


def test_caisse_equilibree_zero():
    assert is_cash_balanced(0.0, 0.0) is True, (
        "Deux montants nuls (0.0 et 0.0) doivent être considérés comme équilibrés."
    )


def test_caisse_non_equilibree():
    assert is_cash_balanced(120.0, 119.5) is False, (
        "Un écart de 0.5 entre 120.0 et 119.5 ne doit pas être considéré comme équilibré."
    )


def test_un_centime_compte_meme_sur_un_grand_montant():
    assert not is_cash_balanced(100_000_000.0, 100_000_000.01), (
        "Un écart d’un centime reste un écart, quel que soit le total."
    )


def test_arrondir_chaque_montant():
    assert is_cash_balanced(2.001, 2.004), "Compare les montants arrondis à deux décimales."
    assert not is_cash_balanced(2.004, 2.006), "Arrondis séparément avant de comparer."
    assert cash_gap(2.004, 2.006) == 0.01, "Arrondis chaque montant avant de calculer la différence."
