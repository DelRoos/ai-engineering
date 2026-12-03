"""Tests de l'exercice « Réparer le script du cahier de ventes »."""

from exercice import compute_daily_report


def test_rapport_journee_complete():
    result = compute_daily_report("Awa", 6500, 4200)
    expected = "Awa : 10700 FCFA (matin 6500, après-midi 4200)"
    assert result == expected, (
        f"Pour ('Awa', 6500, 4200), attendu {expected!r}, obtenu {result!r}. "
        "Vérifie la somme, la ponctuation et l'accent dans « après-midi »."
    )


def test_rapport_matin_nul():
    result = compute_daily_report("Moussa", 0, 8300)
    expected = "Moussa : 8300 FCFA (matin 0, après-midi 8300)"
    assert result == expected, (
        f"Quand les ventes du matin valent 0, attendu {expected!r}, obtenu {result!r}."
    )


def test_rapport_apres_midi_nul():
    result = compute_daily_report("Aminata", 9100, 0)
    expected = "Aminata : 9100 FCFA (matin 9100, après-midi 0)"
    assert result == expected, (
        f"Quand les ventes de l'après-midi valent 0, attendu {expected!r}, obtenu {result!r}."
    )


def test_rapport_journee_vide():
    result = compute_daily_report("Ibrahima", 0, 0)
    expected = "Ibrahima : 0 FCFA (matin 0, après-midi 0)"
    assert result == expected, (
        f"Quand aucune vente n'a eu lieu, attendu {expected!r}, obtenu {result!r}."
    )
