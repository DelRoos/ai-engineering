"""Tests de l'exercice « Carnet des prix avec un dictionnaire »."""

import pytest
from exercice import apply_price_updates, get_price, register_default_product


def test_get_price_present_et_absent():
    catalog = {"Beignet": 100, "Bissap": 250, "Eau": 0}
    assert get_price(catalog, "Bissap") == 250, (
        "Pour 'Bissap', attendu 250 FCFA."
    )
    assert get_price(catalog, "Eau", 500) == 0, (
        "Un produit présent à 0 FCFA doit renvoyer 0, pas la valeur par défaut."
    )
    assert get_price(catalog, "Ataya") == 0, (
        "Pour un produit absent sans défaut précisé, attendu 0."
    )
    assert get_price(catalog, "Ataya", 150) == 150, (
        "Pour un produit absent avec default=150, attendu 150."
    )


def test_get_price_default_negatif():
    with pytest.raises(ValueError):
        get_price({"Beignet": 100}, "Ataya", -10)


def test_register_default_product_ajout_et_conservation():
    catalog = {"Beignet": 100}
    res_new = register_default_product(catalog, "Gnamakoudji", 300)
    assert res_new == 300, (
        f"Pour un nouveau produit à 300 FCFA, attendu 300, obtenu {res_new!r}."
    )
    assert catalog["Gnamakoudji"] == 300, (
        "Le nouveau produit doit être ajouté dans catalog."
    )

    res_existing = register_default_product(catalog, "Beignet", 500)
    assert res_existing == 100, (
        f"Un produit déjà présent doit garder son prix (100), obtenu {res_existing!r}."
    )
    assert catalog["Beignet"] == 100, (
        "register_default_product ne doit pas écraser un prix déjà existant."
    )


def test_register_default_product_prix_nul_et_invalides():
    catalog = {}
    assert register_default_product(catalog, "Sachet", 0) == 0, (
        "Un prix de 0 FCFA doit être accepté."
    )
    with pytest.raises(ValueError):
        register_default_product(catalog, "   ", 100)
    with pytest.raises(ValueError):
        register_default_product(catalog, "Café", -50)


def test_apply_price_updates_nominal_et_copie():
    catalog = {"Beignet": 100, "Bissap": 250}
    updates = {"Bissap": 300, "Bouye": 400, "Sachet": 0}
    result = apply_price_updates(catalog, updates)
    assert result == {"Beignet": 100, "Bissap": 300, "Bouye": 400, "Sachet": 0}, (
        f"Catalogue mis à jour incorrect : obtenu {result!r}."
    )
    assert catalog == {"Beignet": 100, "Bissap": 250}, (
        "Le dictionnaire d'origine catalog ne doit pas être modifié."
    )


def test_apply_price_updates_vide_et_negatif():
    catalog = {"Beignet": 100}
    assert apply_price_updates(catalog, {}) == {"Beignet": 100}, (
        "Avec updates vide, attendu une copie identique de catalog."
    )
    with pytest.raises(ValueError):
        apply_price_updates(catalog, {"Beignet": -100})
