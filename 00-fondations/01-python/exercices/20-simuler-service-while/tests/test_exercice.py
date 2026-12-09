"""Tests de l'exercice « Simuler le service avec while »."""

import pytest
from exercice import days_to_reach_target, serve_clients


def test_serve_clients_nominal():
    result = serve_clients(23, 5)
    assert result == 4, (
        f"Pour initial_stock=23 et batch_size=5, attendu 4 clients servis, obtenu {result!r}."
    )
    assert serve_clients(3, 1) == 3, (
        "Avec batch_size=1 et initial_stock=3, attendu 3 clients servis."
    )


def test_serve_clients_stock_exact():
    result = serve_clients(15, 5)
    assert result == 3, (
        f"Pour initial_stock=15 et batch_size=5, attendu 3 (attention à >= et non >), obtenu {result!r}."
    )


def test_serve_clients_stock_insuffisant():
    assert serve_clients(4, 5) == 0, "Avec 4 beignets et des sachets de 5, attendu 0 client."
    assert serve_clients(0, 5) == 0, "Avec un stock de 0, attendu 0 client."
    assert serve_clients(-2, 5) == 0, "Avec un stock négatif, attendu 0 client."


def test_serve_clients_batch_invalide():
    for bad_batch in (0, -3):
        with pytest.raises(ValueError):
            serve_clients(20, bad_batch)


def test_days_to_reach_target_nominal():
    result = days_to_reach_target(1500, 5000)
    assert result == 4, (
        f"Pour daily_profit=1500 et target=5000, attendu 4 jours (4*1500=6000), obtenu {result!r}."
    )
    assert days_to_reach_target(1000, 1001) == 2, (
        "Pour daily_profit=1000 et target=1001, il faut 2 jours (saved doit démarrer à 0)."
    )
    assert days_to_reach_target(1, 2) == 2, (
        "Pour daily_profit=1 et target=2, attendu 2 jours."
    )
    assert days_to_reach_target(1000, 1) == 1, (
        "Pour daily_profit=1000 et target=1, attendu 1 jour."
    )


def test_days_to_reach_target_exact():
    result = days_to_reach_target(2000, 6000)
    assert result == 3, (
        f"Pour daily_profit=2000 et target=6000, attendu 3 jours (attention à < et non <=), obtenu {result!r}."
    )


def test_days_to_reach_target_nul_ou_negatif():
    assert days_to_reach_target(1000, 0) == 0, "Pour target=0, attendu 0 jour."
    assert days_to_reach_target(0, 0) == 0, "Pour target=0 et daily_profit=0, attendu 0 jour sans erreur."
    assert days_to_reach_target(0, -500) == 0, "Pour target=-500, attendu 0 jour."


def test_days_to_reach_target_profit_invalide():
    for bad_profit in (0, -500):
        with pytest.raises(ValueError):
            days_to_reach_target(bad_profit, 3000)
