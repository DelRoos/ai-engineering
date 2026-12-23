"""Tests de l'exercice « Calculer sur des colonnes avec awk, tr, head et tail »."""

import pytest
from exercice import awk_filter_and_sum, head_tail, tr_transform


def test_tr_transform_remplacement_suppression_compression():
    assert (
        tr_transform(
            "kar-01   beurre",
            set1="abcdefghijklmnopqrstuvwxyz",
            set2="ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        )
        == "KAR-01   BEURRE"
    ), "tr doit remplacer chaque minuscule par la majuscule correspondante."

    assert tr_transform("kar-01;25 000 FCFA", set1=" ", delete=True) == "kar-01;25000FCFA", (
        "tr -d ' ' doit supprimer tous les espaces."
    )

    assert tr_transform("KAR-01   Afi   62500", set1=" ", squeeze=True) == "KAR-01 Afi 62500", (
        "tr -s ' ' doit compresser les suites d'espaces en un seul espace."
    )

    assert tr_transform("aaabbb", set1="a", set2="X", delete=True, squeeze=True) == "bbb", (
        "Avec delete=True et squeeze=True, les caractères de set1 sont supprimés sans toucher à set2."
    )

    assert tr_transform("abc", set1="abc", set2="X") == "XXX", (
        "Si set2 est plus court que set1, tr répète le dernier caractère de set2."
    )

    assert tr_transform("aaab", set1="a", set2="X", squeeze=True) == "Xb", (
        "tr -s doit compresser les répétitions du caractère remplacé."
    )

    with pytest.raises(ValueError):
        tr_transform("texte")

    with pytest.raises(ValueError):
        tr_transform("texte", delete=True, set1="")


def test_head_tail_modes():
    lignes = ["header", "L1", "L2", "L3", "L4"]
    assert head_tail(lignes, "head", 0) == [], "head -n 0 doit renvoyer []."
    assert head_tail(lignes, "head", 2) == ["header", "L1"], "head -n 2 doit garder les 2 premières."
    assert head_tail(lignes, "head_drop_last", 0) == lignes, (
        "head -n -0 doit garder toutes les lignes."
    )
    assert head_tail(lignes, "head_drop_last", 2) == ["header", "L1", "L2"], (
        "head -n -2 doit exclure les 2 dernières lignes."
    )
    assert head_tail(lignes, "tail", 2) == ["L3", "L4"], "tail -n 2 doit garder les 2 dernières."
    assert head_tail(lignes, "tail", 0) == [], "tail -n 0 doit renvoyer une liste vide."
    assert head_tail(lignes, "tail_from", 1) == lignes, (
        "tail -n +1 doit renvoyer toutes les lignes."
    )
    assert head_tail(lignes, "tail_from", 2) == ["L1", "L2", "L3", "L4"], (
        "tail -n +2 doit sauter l'en-tête et démarrer à la ligne 2."
    )

    with pytest.raises(ValueError):
        head_tail(lignes, "tail_from", 0)

    with pytest.raises(ValueError):
        head_tail(lignes, "head", -1)

    with pytest.raises(ValueError):
        head_tail(lignes, "head_drop_last", -1)

    with pytest.raises(ValueError):
        head_tail(lignes, "tail", -1)

    with pytest.raises(ValueError):
        head_tail(lignes, "inconnu", 2)


def test_awk_filter_and_sum_csv_et_espaces():
    ventes = [
        "produit;quantite_kg;montant_fcfa",
        "beurre_karite;10;18000",
        "savon_karite;4;3200",
        "huile_karite;5;12500",
        "noix_brutes;15;4500",
    ]
    lignes, total = awk_filter_and_sum(ventes, delimiter=";", min_amount=5000, amount_col=3, label_col=1)
    assert lignes == [
        "beurre_karite 18000",
        "huile_karite 12500",
    ], "awk doit sauter l'en-tête et ne garder que les montants > 5000."
    assert total == 30500.0, f"Attendu 30500.0 (18000 + 12500), obtenu {total}."

    # Sans sauter l'en-tête, sur un tableau séparé par des espaces multiples (delimiter="")
    brut = [
        "beurre_karite   25   45000",
        "noix_brutes    120   30000",
    ]
    lignes2, total2 = awk_filter_and_sum(
        brut, delimiter="", min_amount=35000, amount_col=3, label_col=1, skip_header=False
    )
    assert lignes2 == ["beurre_karite 45000"], "Avec delimiter='', awk doit découper sur les espaces multiples."
    assert total2 == 45000.0, "Le total pour montant > 35000 doit valoir 45000.0."

    with pytest.raises(ValueError):
        awk_filter_and_sum(ventes, amount_col=0)

    with pytest.raises(ValueError):
        awk_filter_and_sum(ventes, label_col=0)

    with pytest.raises(ValueError):
        awk_filter_and_sum(["a;b"], delimiter=";", amount_col=3, skip_header=False)
