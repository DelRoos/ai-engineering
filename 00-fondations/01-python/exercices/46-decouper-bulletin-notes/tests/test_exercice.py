"""Tests de l'exercice « Découper un bulletin de notes en fonctions »."""

import pytest
from exercice import (
    build_report_card,
    compute_average,
    determine_mention,
    is_admitted,
)


def test_compute_average_nominal_limites_et_erreurs():
    avg = compute_average([13.0, 14.5, 16.0])
    assert avg == 14.5, (
        f"Moyenne attendue 14.5, obtenu {avg!r}."
    )
    avg_round = compute_average([10.0, 11.0, 12.0, 14.0, 14.0, 13.0])
    assert avg_round == 12.33, (
        f"Moyenne arrondie à 2 décimales attendue 12.33, obtenu {avg_round!r}."
    )
    assert compute_average([0.0, 20.0]) == 10.0, (
        "Les bornes exactes 0 et 20 doivent être acceptées."
    )
    with pytest.raises(ValueError):
        compute_average([])
    with pytest.raises(ValueError):
        compute_average([12.0, -0.5])
    with pytest.raises(ValueError):
        compute_average([12.0, 20.5])


def test_determine_mention_paliers_et_erreurs():
    assert determine_mention(16.0) == "Très bien", "16.0 doit donner 'Très bien'."
    assert determine_mention(15.99) == "Bien", "15.99 doit donner 'Bien'."
    assert determine_mention(14.0) == "Bien", "14.0 doit donner 'Bien'."
    assert determine_mention(13.99) == "Assez bien", "13.99 doit donner 'Assez bien'."
    assert determine_mention(12.0) == "Assez bien", "12.0 doit donner 'Assez bien'."
    assert determine_mention(11.99) == "Passable", "11.99 doit donner 'Passable'."
    assert determine_mention(10.0) == "Passable", "10.0 doit donner 'Passable'."
    assert determine_mention(9.99) == "Insuffisant", "9.99 doit donner 'Insuffisant'."
    assert determine_mention(0.0) == "Insuffisant", "0.0 doit donner 'Insuffisant'."
    assert determine_mention(20.0) == "Très bien", "20.0 doit donner 'Très bien'."
    with pytest.raises(ValueError):
        determine_mention(-1.0)
    with pytest.raises(ValueError):
        determine_mention(20.1)


def test_is_admitted_seuil():
    assert is_admitted(10.0) is True, "10.0 doit être admis avec le seuil par défaut."
    assert is_admitted(9.99) is False, "9.99 ne doit pas être admis avec le seuil par défaut."
    assert is_admitted(11.5, passing_grade=12.0) is False, (
        "11.5 avec un seuil de 12.0 doit renvoyer False."
    )
    assert is_admitted(12.0, passing_grade=12.0) is True, (
        "12.0 avec un seuil de 12.0 doit renvoyer True."
    )


def test_build_report_card_nominal_et_erreur():
    card = build_report_card("Afi", [15.0, 17.0, 16.0])
    assert card == {
        "student": "Afi",
        "average": 16.0,
        "mention": "Très bien",
        "admitted": True,
    }, f"Bulletin inattendu : {card!r}."

    card_pass = build_report_card("Binta", [10.0, 10.0])
    assert card_pass == {
        "student": "Binta",
        "average": 10.0,
        "mention": "Passable",
        "admitted": True,
    }, f"Avec 10.0 de moyenne et le seuil par défaut, l'élève doit être admis : {card_pass!r}."

    card_custom = build_report_card("Kodjo", [11.0, 11.0], passing_grade=12.0)
    assert card_custom == {
        "student": "Kodjo",
        "average": 11.0,
        "mention": "Passable",
        "admitted": False,
    }, f"Bulletin avec seuil personnalisé inattendu : {card_custom!r}."

    with pytest.raises(ValueError):
        build_report_card("Afi", [])
