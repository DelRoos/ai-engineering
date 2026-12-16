"""Tests de l'exercice « Ticket de caisse avec *args, **kwargs et paramètres spéciaux »."""

import pytest
from exercice import apply_checkout_options, format_receipt, sum_items


def test_sum_items_nominal_et_erreurs():
    total = sum_items(1200.0, 450.5, 349.5)
    assert total == 2000.0, (
        f"Somme attendue 2000.0 pour (1200.0, 450.5, 349.5), obtenu {total!r}."
    )
    single = sum_items(0.0)
    assert single == 0.0, f"Un article gratuit doit donner 0.0, obtenu {single!r}."

    rounded = sum_items(10.111, 20.222)
    assert rounded == 30.33, (
        f"La somme doit être arrondie à 2 décimales (30.33 attendu, obtenu {rounded!r})."
    )

    with pytest.raises(ValueError):
        sum_items()
    with pytest.raises(ValueError):
        sum_items(500.0, -10.0)


def test_apply_checkout_options_signature_et_calcul():
    net = apply_checkout_options(5000.0, discount=750.0, delivery_fee=1000.0)
    assert net == 5250.0, (
        f"5000 - 750 + 1000 doit donner 5250.0, obtenu {net!r}."
    )
    default_net = apply_checkout_options(3200.0)
    assert default_net == 3200.0, (
        f"Sans remise ni livraison, 3200.0 doit rester 3200.0, obtenu {default_net!r}."
    )
    exact_discount = apply_checkout_options(1500.0, discount=1500.0, delivery_fee=0.0)
    assert exact_discount == 0.0, (
        f"Une remise égale au sous-total doit donner 0.0, obtenu {exact_discount!r}."
    )
    zero_subtotal = apply_checkout_options(0.0)
    assert zero_subtotal == 0.0, (
        f"Un sous-total de 0.0 doit être accepté et renvoyer 0.0, obtenu {zero_subtotal!r}."
    )
    rounded_net = apply_checkout_options(100.111, discount=0.0, delivery_fee=0.222)
    assert rounded_net == 100.33, (
        f"Le résultat doit être arrondi à 2 décimales (100.33 attendu, obtenu {rounded_net!r})."
    )

    # Vérifie que subtotal est positionnel uniquement (/)
    with pytest.raises(TypeError):
        apply_checkout_options(subtotal=1000.0)  # type: ignore[call-arg]

    # Vérifie que discount et delivery_fee sont nommés uniquement (*)
    with pytest.raises(TypeError):
        apply_checkout_options(1000.0, 100.0)  # type: ignore[misc]

    with pytest.raises(ValueError, match="ne peut pas être négatif"):
        apply_checkout_options(-1.0)
    with pytest.raises(ValueError):
        apply_checkout_options(1000.0, discount=-50.0)
    with pytest.raises(ValueError):
        apply_checkout_options(1000.0, discount=1001.0)
    with pytest.raises(ValueError):
        apply_checkout_options(1000.0, delivery_fee=-100.0)


def test_format_receipt_nominal_et_erreurs():
    receipt = format_receipt(
        "  Mariam  ",
        ("Attiéké", 500.0),
        ("Poisson braisé", 2500.0),
        city="Abidjan",
        payment="Wave",
    )
    assert receipt == {
        "customer": "Mariam",
        "item_count": 2,
        "total": 3000.0,
        "metadata": {"city": "Abidjan", "payment": "Wave"},
    }, f"Ticket inattendu : {receipt!r}."

    empty_items = format_receipt("Kouassi")
    assert empty_items == {
        "customer": "Kouassi",
        "item_count": 0,
        "total": 0.0,
        "metadata": {},
    }, f"Ticket sans articles inattendu : {empty_items!r}."

    free_item = format_receipt("Kouassi", ("Sac", 0.0))
    assert free_item["total"] == 0.0, (
        f"Un article gratuit (0.0) doit être accepté, obtenu {free_item!r}."
    )
    rounded_receipt = format_receipt("Kouassi", ("Riz", 10.111), ("Mil", 20.222))
    assert rounded_receipt["total"] == 30.33, (
        f"Le total du ticket doit être arrondi à 2 décimales (30.33 attendu, obtenu {rounded_receipt!r})."
    )

    with pytest.raises(ValueError):
        format_receipt("   ", ("Mangue", 300.0))
    with pytest.raises(ValueError):
        format_receipt("Kouassi", ("Mangue", -300.0))
