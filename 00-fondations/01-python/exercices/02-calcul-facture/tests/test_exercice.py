"""Tests de l'exercice « La facture du cahier d'Ibrahima »."""

from exercice import compute_invoice_total


def test_facture_avec_remise():
    result = compute_invoice_total(150, 6, 100)
    assert result == 800, (
        f"Pour 6 articles à 150 FCFA avec 100 FCFA de remise, attendu 800, obtenu {result}. "
        "As-tu bien multiplié le prix par la quantité avant de soustraire la remise ?"
    )


def test_facture_sans_remise():
    result = compute_invoice_total(350, 3, 0)
    assert result == 1050, (
        f"Pour 3 articles à 350 FCFA sans remise, attendu 1050, obtenu {result}."
    )


def test_quantite_nulle():
    result = compute_invoice_total(500, 0, 0)
    assert result == 0, (
        f"Pour 0 article acheté, le total doit être 0, tu as renvoyé {result}. "
        "Attention à ne pas additionner le prix et la quantité."
    )


def test_remise_totale():
    result = compute_invoice_total(250, 2, 500)
    assert result == 0, (
        f"Quand la remise (500 FCFA) couvre exactement le sous-total (2 x 250 = 500 FCFA), "
        f"attendu 0, obtenu {result}."
    )
