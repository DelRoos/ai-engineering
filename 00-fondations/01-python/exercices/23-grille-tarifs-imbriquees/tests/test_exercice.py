"""Tests de l'exercice « Grille de tarifs et combinaisons »."""

from exercice import count_pair_combinations, format_price_table


def test_format_price_table_nominal():
    result = format_price_table(2, 3, 150)
    expected = "150 300 450\n300 600 900"
    assert result == expected, (
        f"Pour rows=2, cols=3, unit_price=150, attendu {expected!r}, obtenu {result!r}."
    )


def test_format_price_table_defaut_et_un_element():
    assert format_price_table(1, 1) == "100", (
        "Pour rows=1, cols=1 et unit_price=100 par défaut, attendu '100'."
    )
    assert format_price_table(3, 2) == "100 200\n200 400\n300 600", (
        "Vérifie l'ordre lignes/colonnes et le unit_price=100 par défaut."
    )


def test_format_price_table_limites():
    assert format_price_table(0, 3) == "", "Avec rows=0, attendu une chaîne vide."
    assert format_price_table(3, 0) == "", "Avec cols=0, attendu une chaîne vide."
    assert format_price_table(-1, 2) == "", "Avec rows=-1, attendu une chaîne vide."
    assert format_price_table(2, -2) == "", "Avec cols=-2, attendu une chaîne vide."


def test_count_pair_combinations_nominal():
    # Pour 1000 FCFA avec 1..10 beignets (100) et 1..4 jus (250) :
    # j=2 (500) -> b=5 ; j=4 -> b=0 (exclu car b >= 1). Donc 1 solution ?
    # Testons 1200 FCFA avec max_beignets=10, max_jus=5 :
    # j=2 (500) -> b=7 ; j=4 (1000) -> b=2. Total : 2 paires.
    result = count_pair_combinations(10, 5, 1200)
    assert result == 2, (
        f"Pour max_beignets=10, max_jus=5, target_total=1200, attendu 2 paires, obtenu {result!r}."
    )


def test_count_pair_combinations_limites():
    # Avec target_total=350, b=1 et j=1 donne 100 + 250 = 350
    assert count_pair_combinations(1, 1, 350) == 1, (
        "Les bornes max_beignets=1 et max_jus=1 doivent être incluses (100+250=350)."
    )
    assert count_pair_combinations(1, 1, 450) == 0, (
        "max_beignets=1 ne doit pas tester b=2 (2*100+250=450)."
    )
    assert count_pair_combinations(5, 5, 50) == 0, "Pour 50 FCFA, aucune paire valide."
    assert count_pair_combinations(0, 5, 350) == 0, "Si max_beignets=0, attendu 0."
    assert count_pair_combinations(5, 0, 350) == 0, "Si max_jus=0, attendu 0."
