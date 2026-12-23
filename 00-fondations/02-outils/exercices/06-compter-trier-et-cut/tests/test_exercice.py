"""Tests de l'exercice « Compter, trier et extraire des colonnes »."""

import pytest
from exercice import cut_fields, sort_and_uniq, wc_stats


def test_wc_stats_utf8_et_vide():
    texte = "karité\nbeurre pur\n"
    lignes, mots, chars, octets = wc_stats(texte)
    assert (lignes, mots, chars, octets) == (2, 3, 18, 19), (
        f"Attendu (2, 3, 18, 19) pour {texte!r} (é occupe 2 octets en UTF-8), "
        f"obtenu {(lignes, mots, chars, octets)}."
    )

    assert wc_stats("") == (0, 0, 0, 0), "Une chaîne vide doit renvoyer (0, 0, 0, 0)."
    assert wc_stats("Lome") == (0, 1, 4, 4), (
        "Sans saut de ligne final, wc -l compte 0 saut de ligne et 1 mot."
    )


def test_sort_and_uniq_numerique_et_comptage():
    ventes = [
        "LOT-B;noix;120;36000",
        "LOT-A;beurre;9;16200",
        "LOT-C;savon;40;32000",
    ]
    trie_num = sort_and_uniq(ventes, delimiter=";", key_col=3, numeric=True)
    assert trie_num == [
        "LOT-A;beurre;9;16200",
        "LOT-C;savon;40;32000",
        "LOT-B;noix;120;36000",
    ], "Le tri numérique sur la colonne 3 doit placer 9 avant 40 puis 120 (pas alphabétique)."

    trie_desc = sort_and_uniq(ventes, delimiter=";", key_col=4, numeric=True, reverse=True)
    assert trie_desc[0] == "LOT-B;noix;120;36000", (
        "Avec reverse=True sur la colonne 4, 36000 doit arriver en tête."
    )

    produits = ["noix", "beurre", "noix", "savon", "beurre", "noix"]
    assert sort_and_uniq(produits, count_uniq=True) == [
        "2 beurre",
        "3 noix",
        "1 savon",
    ], "sort suivi de uniq -c doit regrouper et compter chaque produit."

    with pytest.raises(ValueError):
        sort_and_uniq(ventes, delimiter=";", key_col=0)


def test_cut_fields_ordre_et_only_delimited():
    lignes = [
        "code;client;produit;montant",
        "K-01;Afi;beurre;62500",
        "K-02;Kossi;noix;48000",
        "# Fin export",
    ]
    # cut -d ';' -f 4,2 -s garde l'ordre d'origine (2 puis 4) et ignore le commentaire.
    res = cut_fields(lignes, delimiter=";", fields=[4, 2], only_delimited=True)
    assert res == [
        "client;montant",
        "Afi;62500",
        "Kossi;48000",
    ], "cut -f 4,2 -s doit afficher les colonnes 2 puis 4 et ignorer '# Fin export'."

    # Sans only_delimited, la ligne sans ';' est conservée intacte.
    res_all = cut_fields(lignes, delimiter=";", fields=[1], only_delimited=False)
    assert res_all[-1] == "# Fin export", (
        "Sans only_delimited, cut doit conserver les lignes sans délimiteur."
    )

    with pytest.raises(ValueError):
        cut_fields(lignes, delimiter=";;", fields=[1])

    with pytest.raises(ValueError):
        cut_fields(lignes, delimiter=";", fields=[0])
