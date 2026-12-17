"""Tests de l'exercice « Commandes de mangues avec @classmethod et @staticmethod »."""

import pytest
from exercice import ExpressMangoOrder, MangoOrder


def test_staticmethod_validation_et_formatage():
    assert MangoOrder.is_valid_quantity(1) is True, (
        "1 est une quantité valide et doit renvoyer True."
    )
    assert MangoOrder.is_valid_quantity(7) is True, (
        "7 est une quantité valide et doit renvoyer True."
    )
    assert MangoOrder.is_valid_quantity(0) is False, (
        "0 n'est pas une quantité valide et doit renvoyer False."
    )
    assert MangoOrder.is_valid_quantity(-3) is False, (
        "-3 n'est pas une quantité valide et doit renvoyer False."
    )
    assert MangoOrder.is_valid_quantity(True) is False, (
        "Un booléen ne doit pas être accepté comme quantité entière."
    )
    assert MangoOrder.is_valid_quantity(2.5) is False, (  # type: ignore[arg-type]
        "Un flottant ne doit pas être accepté comme quantité entière."
    )

    assert MangoOrder.format_fcfa(13_500) == "13 500 FCFA", (
        f"Format attendu '13 500 FCFA', obtenu {MangoOrder.format_fcfa(13_500)!r}."
    )
    assert MangoOrder.format_fcfa(850) == "850 FCFA", (
        f"Format attendu '850 FCFA', obtenu {MangoOrder.format_fcfa(850)!r}."
    )

    ordre = MangoOrder("Amélie", 2, 1500)
    assert ordre.format_fcfa(1_250_000) == "1 250 000 FCFA", (
        "La méthode statique doit aussi fonctionner depuis une instance."
    )


def test_init_et_validation():
    cmd = MangoOrder("  Mangues Kent  ", 3, 2200)
    assert cmd.product == "Mangues Kent", (
        f"Le produit doit être nettoyé avec strip(), obtenu {cmd.product!r}."
    )
    assert cmd.total_with_delivery() == 7600, (
        f"3 * 2200 + 1000 = 7600 attendu, obtenu {cmd.total_with_delivery()!r}."
    )

    cmd_min = MangoOrder("Mangues", 1, 1)
    assert cmd_min.unit_price == 1, (
        "Un prix unitaire de 1 FCFA doit être accepté."
    )

    with pytest.raises(ValueError):
        MangoOrder("   ", 3, 2200)
    with pytest.raises(ValueError):
        MangoOrder("Kent", 0, 2200)
    with pytest.raises(ValueError):
        MangoOrder("Kent", 3, 0)
    with pytest.raises(ValueError):
        MangoOrder("Kent", 3, -500)


def test_classmethod_from_csv_line_et_from_dict_avec_cls():
    cmd_csv = MangoOrder.from_csv_line("  Mangues Brooks , 5 , 1800 \n")
    assert type(cmd_csv) is MangoOrder, (
        f"MangoOrder.from_csv_line doit renvoyer un MangoOrder, obtenu {type(cmd_csv)!r}."
    )
    assert cmd_csv.product == "Mangues Brooks" and cmd_csv.quantity == 5 and cmd_csv.unit_price == 1800, (
        f"Attributs CSV inattendus : {cmd_csv.product!r}, {cmd_csv.quantity!r}, {cmd_csv.unit_price!r}."
    )
    assert cmd_csv.total_with_delivery() == 10_000, (
        f"5 * 1800 + 1000 = 10000 attendu, obtenu {cmd_csv.total_with_delivery()!r}."
    )

    # Vérifie que cls est bien utilisé sur la sous-classe ExpressMangoOrder
    express_csv = ExpressMangoOrder.from_csv_line("Mangues Amélie,4,2100")
    assert type(express_csv) is ExpressMangoOrder, (
        "ExpressMangoOrder.from_csv_line doit renvoyer une instance de ExpressMangoOrder (via cls)."
    )
    assert express_csv.total_with_delivery() == 10_900, (
        f"4 * 2100 + 2500 = 10900 attendu pour ExpressMangoOrder, obtenu {express_csv.total_with_delivery()!r}."
    )

    express_dict = ExpressMangoOrder.from_dict(
        {"product": "Mangues séchées", "quantity": 6, "unit_price": 2500}
    )
    assert type(express_dict) is ExpressMangoOrder, (
        "ExpressMangoOrder.from_dict doit renvoyer une instance de ExpressMangoOrder (via cls)."
    )
    assert express_dict.total_with_delivery() == 17_500, (
        f"6 * 2500 + 2500 = 17500 attendu, obtenu {express_dict.total_with_delivery()!r}."
    )

    with pytest.raises(ValueError):
        MangoOrder.from_csv_line("Mangues,4")
    with pytest.raises(ValueError):
        MangoOrder.from_csv_line("Mangues,4,2000,extra")
    with pytest.raises(ValueError):
        MangoOrder.from_csv_line("Mangues,abc,2000")
    with pytest.raises(ValueError):
        MangoOrder.from_csv_line("Mangues,-1,2000")
