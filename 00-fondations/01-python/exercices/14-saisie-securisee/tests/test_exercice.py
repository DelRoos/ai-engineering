"""Tests de l'exercice « Saisie utilisateur sécurisée »."""

import pytest
from exercice import ask_product_name, parse_order_input


def test_parse_order_input_nominal():
    result = parse_order_input("  Mangue Séchée : 12  ")
    assert result == "mangue séchée x12", (
        f"Pour '  Mangue Séchée : 12  ', attendu 'mangue séchée x12', obtenu {result!r}."
    )


def test_parse_order_input_sans_espaces():
    result = parse_order_input("bissap:1")
    assert result == "bissap x1", (
        f"Pour 'bissap:1', attendu 'bissap x1', obtenu {result!r}."
    )


def test_parse_order_input_invalides():
    invalids = [
        "",
        "   ",
        "bissap",
        "bissap:2:3",
        " : 4",
        "bissap : ",
        "bissap : trois",
        "bissap : 0",
        "bissap : -3",
        "bissap : 2.5",
    ]
    for raw in invalids:
        with pytest.raises(ValueError):
            parse_order_input(raw)


def test_ask_product_name_nominal(monkeypatch):
    seen_prompts = []

    def fake_input(prompt: str) -> str:
        seen_prompts.append(prompt)
        return "  Arachide Grillée \n"

    monkeypatch.setattr("builtins.input", fake_input)
    result = ask_product_name("Nom : ")
    assert seen_prompts == ["Nom : "], (
        f"Le prompt passé à input() devrait être 'Nom : ', obtenu {seen_prompts!r}."
    )
    assert result == "arachide grillée", (
        f"Pour '  Arachide Grillée \\n', attendu 'arachide grillée', obtenu {result!r}."
    )


def test_ask_product_name_vide(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "   ")
    with pytest.raises(ValueError):
        ask_product_name()
