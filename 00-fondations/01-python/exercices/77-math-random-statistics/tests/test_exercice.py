"""Tests de l'exercice « Entrepôt de mangues : math, random et statistics »."""

import statistics

import pytest
from exercice import (
    compute_crate_plan,
    draw_inspection_sample,
    summarize_sales,
    totals_match,
)


def test_compute_crate_plan_et_erreurs():
    with pytest.raises(ValueError):
        compute_crate_plan(-1, 10)
    with pytest.raises(ValueError):
        compute_crate_plan(20, 0)
    with pytest.raises(ValueError):
        compute_crate_plan(20, -5)

    assert compute_crate_plan(0, 12) == {"needed_crates": 0, "full_crates": 0}, (
        "Avec 0 kg, needed_crates et full_crates doivent valoir 0."
    )
    assert compute_crate_plan(1.2, 0.5) == {"needed_crates": 3, "full_crates": 2}, (
        "Une capacité inférieure à 1 kg (0.5 kg) doit être acceptée."
    )
    assert compute_crate_plan(87, 15) == {"needed_crates": 6, "full_crates": 5}, (
        "Pour 87 kg en caisses de 15 kg, il faut 6 caisses dont 5 pleines."
    )
    assert compute_crate_plan(60, 15) == {"needed_crates": 4, "full_crates": 4}, (
        "Pour une division exacte (60 / 15), needed_crates et full_crates valent 4."
    )


def test_draw_inspection_sample_reproductible():
    crates = ["M1", "M2", "M3", "M4", "M5", "M6", "M7"]
    with pytest.raises(ValueError, match="échantillon"):
        draw_inspection_sample(crates, -1, 42)
    with pytest.raises(ValueError, match="échantillon"):
        draw_inspection_sample(crates, 8, 42)

    assert draw_inspection_sample(crates, 0, 42) == [], (
        "Un échantillon de taille 0 doit renvoyer une liste vide."
    )
    full = draw_inspection_sample(crates, len(crates), 42)
    assert len(full) == len(crates) and set(full) == set(crates), (
        "Un échantillon de la taille complète de la liste doit être autorisé."
    )

    first = draw_inspection_sample(crates, 3, 99)
    second = draw_inspection_sample(crates, 3, 99)
    assert first == second, (
        "Avec la même graine (seed=99), le tirage doit être reproductible."
    )
    assert len(first) == 3 and len(set(first)) == 3, (
        "L'échantillon doit contenir 3 caisses distinctes sans remise."
    )
    assert crates == ["M1", "M2", "M3", "M4", "M5", "M6", "M7"], (
        "draw_inspection_sample ne doit pas modifier la liste d'origine."
    )

    other = draw_inspection_sample(crates, 3, 1234)
    assert other != first, (
        "Deux graines différentes doivent produire des tirages différents."
    )


def test_summarize_sales_et_cas_limites():
    with pytest.raises(ValueError, match="vide"):
        summarize_sales([])

    single = summarize_sales([4200])
    assert single == {
        "mean": 4200.0,
        "median": 4200.0,
        "modes": [4200],
        "stdev": None,
        "pstdev": 0.0,
    }, f"Résumé inattendu pour un seul montant : {single!r}."

    pair = summarize_sales([1000, 3000])
    assert pair["stdev"] == round(statistics.stdev([1000, 3000]), 2), (
        "Avec exactement 2 valeurs, stdev doit être calculé et non None."
    )

    # Série avec stdev/pstdev ayant plus de 2 décimales (763.7626... et 623.6095...)
    amounts = [1000, 2000, 2500, 2000, 3500, 26000]
    summary = summarize_sales(amounts)
    expected = {
        "mean": round(statistics.mean(amounts), 2),
        "median": float(statistics.median(amounts)),
        "modes": [2000],
        "stdev": round(statistics.stdev(amounts), 2),
        "pstdev": round(statistics.pstdev(amounts), 2),
    }
    assert summary == expected, (
        f"Résumé attendu {expected!r}, obtenu {summary!r}."
    )


def test_totals_match_pres_de_zero():
    assert totals_match(0.1 + 0.2, 0.3) is True, (
        "0.1 + 0.2 et 0.3 doivent être considérés comme proches."
    )
    assert totals_match(1e-12, 0.0) is True, (
        "Un résidu de 1e-12 comparé à 0.0 doit être accepté grâce à abs_tol."
    )
    assert totals_match(0.01, 0.0) is False, (
        "0.01 et 0.0 ne doivent pas être considérés comme égaux."
    )
    assert totals_match(10.0, 10.05, abs_tol=0.1) is True, (
        "totals_match doit respecter le paramètre abs_tol fourni."
    )
