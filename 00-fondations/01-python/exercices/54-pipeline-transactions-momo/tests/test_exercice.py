"""Tests de l'exercice « Pipeline de générateurs Mobile Money »."""

import inspect

from exercice import filter_completed, parse_transactions, total_by_city


def test_parse_transactions_est_generateur_et_nettoie():
    assert inspect.isgeneratorfunction(parse_transactions), (
        "parse_transactions doit être une fonction génératrice utilisant yield."
    )

    lines = (
        line
        for line in [
            "  ",
            "TX10; Abidjan ; 12500 ; OK ",
            "",
            "TX11;Bouaké;4000;ECHEC",
        ]
    )
    flux = parse_transactions(lines)
    assert iter(flux) is flux, "parse_transactions doit renvoyer un générateur."

    items = list(flux)
    assert items == [
        {"id": "TX10", "city": "Abidjan", "amount": 12500, "status": "OK"},
        {"id": "TX11", "city": "Bouaké", "amount": 4000, "status": "ECHEC"},
    ], f"Le découpage des transactions est incorrect : {items!r}."


def test_filter_completed_est_generateur_et_filtre():
    assert inspect.isgeneratorfunction(filter_completed), (
        "filter_completed doit être une fonction génératrice utilisant yield."
    )

    sample = [
        {"id": "T1", "city": "Abidjan", "amount": 999, "status": "OK"},
        {"id": "T2", "city": "Abidjan", "amount": 1000, "status": "OK"},
        {"id": "T3", "city": "Abidjan", "amount": 5000, "status": "ANNULE"},
        {"id": "T4", "city": "Yamoussoukro", "amount": 2500, "status": "OK"},
    ]
    res = list(filter_completed(sample, min_amount=1000))
    assert res == [
        {"id": "T2", "city": "Abidjan", "amount": 1000, "status": "OK"},
        {"id": "T4", "city": "Yamoussoukro", "amount": 2500, "status": "OK"},
    ], f"Seules les transactions OK >= 1000 (borne incluse) doivent rester, obtenu {res!r}."

    # Par défaut min_amount=0.
    par_defaut = list(filter_completed([{"id": "T0", "city": "Daloa", "amount": 0, "status": "OK"}]))
    assert len(par_defaut) == 1, (
        "Avec min_amount=0 par défaut, un montant de 0 avec statut OK doit être conservé."
    )


def test_total_by_city_pipeline_et_cas_limites():
    raw_lines = (
        line
        for line in [
            "TX01;Abidjan;5000;OK",
            "TX02;Bouaké;8000;OK",
            "",
            "TX03;Abidjan;1500;OK",
            "TX04;Abidjan;12000;ECHEC",
            "TX05;Abidjan;3500;OK",
        ]
    )
    total = total_by_city(raw_lines, "Abidjan", min_amount=2000)
    assert total == 8500, (
        f"Pour Abidjan avec min_amount=2000 (5000 + 3500), attendu 8500, obtenu {total!r}."
    )

    # Par défaut min_amount=0.
    assert inspect.signature(total_by_city).parameters["min_amount"].default == 0, (
        "La valeur par défaut de min_amount dans total_by_city doit être 0."
    )
    lignes_2 = ["A1;Korhogo;700;OK", "A2;Korhogo;300;OK"]
    assert total_by_city(lignes_2, "Korhogo") == 1000, (
        "Avec min_amount=0 par défaut, le total pour Korhogo doit être 1000."
    )
    assert total_by_city(lignes_2, "San-Pédro") == 0, (
        "Une ville absente du flux doit donner un total de 0."
    )
    assert total_by_city([], "Abidjan") == 0, (
        "Un flux vide doit donner un total de 0."
    )
