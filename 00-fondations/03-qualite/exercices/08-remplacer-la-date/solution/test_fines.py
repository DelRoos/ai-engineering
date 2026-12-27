"""Tests des amendes de la bibliothèque, valables n'importe quel jour."""

from datetime import date

import fines


def test_early_return_is_free(monkeypatch):
    """Un livre rendu quelques jours avant la date prévue ne coûte rien."""
    monkeypatch.setattr(fines, "get_today", lambda: date(2026, 3, 30))
    assert fines.compute_fine(date(2026, 4, 2)) == 0


def test_last_free_day(monkeypatch):
    """Le dernier jour de tolérance ne coûte rien."""
    monkeypatch.setattr(fines, "get_today", lambda: date(2026, 3, 12))
    assert fines.compute_fine(date(2026, 3, 10)) == 0


def test_every_late_day_counts(monkeypatch):
    """Après la tolérance, tous les jours de retard sont payés."""
    monkeypatch.setattr(fines, "get_today", lambda: date(2026, 3, 17))
    # 7 jours de retard : 7 x 200
    assert fines.compute_fine(date(2026, 3, 10)) == 1_400


def test_fine_has_a_maximum(monkeypatch):
    """Un très long retard ne coûte pas plus que le maximum."""
    monkeypatch.setattr(fines, "get_today", lambda: date(2026, 3, 31))
    # 29 jours de retard : 29 x 200 = 5 800, au-dessus du maximum
    assert fines.compute_fine(date(2026, 3, 2)) == 5_000
