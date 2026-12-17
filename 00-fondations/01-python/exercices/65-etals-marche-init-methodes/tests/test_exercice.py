"""Tests de l'exercice « Étals de marché avec __init__ et méthodes »."""

import pytest
from exercice import MarketStand, count_valid_stands


def test_creation_et_validation_init():
    stand = MarketStand("  Bissap frais  ", 350, stock=15)
    assert stand.product == "Bissap frais", (
        f"Le nom doit être nettoyé avec strip(), obtenu {stand.product!r}."
    )
    assert stand.unit_price == 350, (
        f"Le prix unitaire attendu est 350, obtenu {stand.unit_price!r}."
    )
    assert stand.stock == 15, (
        f"Le stock initial attendu est 15, obtenu {stand.stock!r}."
    )
    assert stand.revenue == 0, (
        f"La recette initiale doit valoir 0, obtenu {stand.revenue!r}."
    )
    assert stand.tags == [], (
        f"Sans argument tags, la liste doit être vide, obtenu {stand.tags!r}."
    )

    stand_defaut = MarketStand("Gingembre", 1)
    assert stand_defaut.stock == 0, (
        f"Sans argument stock, le défaut doit être 0, obtenu {stand_defaut.stock!r}."
    )
    assert stand_defaut.unit_price == 1, (
        f"Un prix unitaire de 1 FCFA doit être accepté, obtenu {stand_defaut.unit_price!r}."
    )

    with pytest.raises(ValueError):
        MarketStand("   ", 250, 5)
    with pytest.raises(ValueError):
        MarketStand("Ataya", 0, 5)
    with pytest.raises(ValueError):
        MarketStand("Ataya", -100, 5)
    with pytest.raises(ValueError):
        MarketStand("Ataya", 200, -1)


def test_tags_independants_entre_instances():
    stand_a = MarketStand("Mangues", 400, 10)
    stand_b = MarketStand("Papayes", 500, 8)
    stand_a.tags.append("bio")

    assert stand_a.tags == ["bio"], (
        f"stand_a.tags doit contenir ['bio'], obtenu {stand_a.tags!r}."
    )
    assert stand_b.tags == [], (
        "Chaque instance doit avoir sa propre liste tags (pas de mutable default), "
        f"obtenu {stand_b.tags!r} pour stand_b."
    )

    source = ["frais"]
    stand_c = MarketStand("Bananes", 300, 12, tags=source)
    source.append("local")
    assert stand_c.tags == ["frais"], (
        "La liste tags passée au constructeur doit être copiée, "
        f"obtenu {stand_c.tags!r}."
    )


def test_sell_restock_stock_value_et_summary():
    stand = MarketStand("Beignets haricot", 125, stock=20)
    montant_1 = stand.sell(6)
    assert montant_1 == 750, (
        f"Vente de 6 à 125 FCFA : attendu 750, obtenu {montant_1!r}."
    )
    assert stand.stock == 14, (
        f"Après vente de 6 sur 20, le stock attendu est 14, obtenu {stand.stock!r}."
    )
    assert stand.revenue == 750, (
        f"La recette attendue est 750, obtenu {stand.revenue!r}."
    )

    montant_2 = stand.sell(4)
    assert montant_2 == 500, (
        f"Deuxième vente de 4 à 125 FCFA : attendu 500, obtenu {montant_2!r}."
    )
    assert stand.revenue == 1250, (
        f"Recette cumulée attendue 1250, obtenu {stand.revenue!r}."
    )
    assert stand.stock == 10, (
        f"Stock restant attendu 10, obtenu {stand.stock!r}."
    )

    nouveau_stock = stand.restock(15)
    assert nouveau_stock == 25 and stand.stock == 25, (
        f"Après restock(15), le stock attendu est 25, obtenu {nouveau_stock!r} / {stand.stock!r}."
    )
    assert stand.stock_value() == 3125, (
        f"Valeur du stock attendue 25 * 125 = 3125, obtenu {stand.stock_value()!r}."
    )
    assert stand.summary() == "Beignets haricot : 25 en stock, 1250 FCFA encaissés", (
        f"Résumé inattendu : {stand.summary()!r}."
    )

    with pytest.raises(ValueError):
        stand.sell(0)
    with pytest.raises(ValueError):
        stand.sell(-3)
    with pytest.raises(ValueError):
        stand.sell(26)
    assert stand.stock == 25 and stand.revenue == 1250, (
        "Une vente refusée ne doit modifier ni le stock ni la recette."
    )

    with pytest.raises(ValueError):
        stand.restock(0)
    with pytest.raises(ValueError):
        stand.restock(-5)

    # Cas limites à 1 et vente exacte de tout le stock
    stand_lim = MarketStand("Ataya", 100, stock=5)
    assert stand_lim.restock(1) == 6, "restock(1) doit être accepté."
    assert stand_lim.sell(1) == 100, "sell(1) doit être accepté."
    assert stand_lim.sell(5) == 500 and stand_lim.stock == 0, (
        "Vendre exactement tout le stock restant (5) doit réussir et laisser stock=0."
    )


def test_instances_independantes_et_count_valid_stands():
    s1 = MarketStand("Mil", 200, 10)
    s2 = MarketStand("Arachide", 300, 10)
    s1.sell(3)
    assert s2.stock == 10 and s2.revenue == 0, (
        "Vendre sur s1 ne doit pas modifier s2."
    )

    elements: list[object] = [
        s1,
        {"product": "Mil", "unit_price": 200},
        MarketStand,
        s2,
        "étal",
    ]
    compte = count_valid_stands(elements)
    assert compte == 2, (
        f"Deux instances de MarketStand attendues (la classe seule ne compte pas), obtenu {compte!r}."
    )
    assert count_valid_stands([]) == 0, (
        "Une liste vide doit renvoyer 0."
    )
