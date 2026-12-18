"""Tests de l'exercice « Interface CLI avec argparse »."""

import argparse

import pytest
from exercice import build_parser, format_command_summary, parse_args


def test_build_parser_description_et_aide():
    parser = build_parser()
    assert isinstance(parser, argparse.ArgumentParser), (
        "build_parser() doit renvoyer une instance de argparse.ArgumentParser."
    )
    assert parser.description is not None and len(parser.description.strip()) > 0, (
        "Le parseur doit avoir une description non vide pour l'aide (--help)."
    )


def test_parse_args_valeurs_par_defaut():
    config = parse_args(["caisse_dakar.csv"])
    assert config == {
        "input_file": "caisse_dakar.csv",
        "min_amount": 0,
        "currency": "FCFA",
        "verbose": False,
    }, f"Configuration par défaut inattendue : {config!r}."


def test_parse_args_toutes_options():
    config = parse_args(
        [
            "recettes_bobo.csv",
            "--min-amount",
            "1500",
            "--currency",
            "XOF",
            "--verbose",
        ]
    )
    assert config == {
        "input_file": "recettes_bobo.csv",
        "min_amount": 1500,
        "currency": "XOF",
        "verbose": True,
    }, f"Configuration complète inattendue : {config!r}."

    config_xaf = parse_args(["ventes_douala.csv", "--currency", "XAF", "--min-amount", "1"])
    assert config_xaf["currency"] == "XAF" and config_xaf["min_amount"] == 1, (
        f"La devise XAF et le seuil 1 doivent être acceptés, obtenu {config_xaf!r}."
    )


def test_parse_args_erreurs_et_limites():
    with pytest.raises(SystemExit):
        parse_args([])

    with pytest.raises(SystemExit):
        parse_args(["caisse.csv", "--currency", "EUR"])

    with pytest.raises(SystemExit):
        parse_args(["caisse.csv", "--min-amount", "mille"])

    with pytest.raises(ValueError):
        parse_args(["caisse.csv", "--min-amount", "-1"])


def test_format_command_summary():
    simple = format_command_summary(
        {
            "input_file": "marche_thies.csv",
            "min_amount": 0,
            "currency": "FCFA",
            "verbose": False,
        }
    )
    assert simple == "Analyse de marche_thies.csv (seuil : 0 FCFA, mode simple)", (
        f"Résumé en mode simple inattendu : {simple!r}."
    )

    detaille = format_command_summary(
        {
            "input_file": "bilan_lomé.csv",
            "min_amount": 2500,
            "currency": "XOF",
            "verbose": True,
        }
    )
    assert detaille == "Analyse de bilan_lomé.csv (seuil : 2500 XOF, mode détaillé)", (
        f"Résumé en mode détaillé inattendu : {detaille!r}."
    )
