"""Tests de l'exercice « Documenter et écrire un convertisseur FCFA »."""

import pytest
from exercice import allocate_budget, convert_xof_to_eur, format_fcfa


def test_docstrings_completes():
    for fn in (convert_xof_to_eur, allocate_budget, format_fcfa):
        doc = fn.__doc__ or ""
        assert len(doc.strip()) >= 20, (
            f"La fonction {fn.__name__} doit avoir une docstring descriptive."
        )
        assert "Args:" in doc and "Returns:" in doc and "Raises:" in doc, (
            f"La docstring de {fn.__name__} doit contenir les sections Args:, Returns: et Raises:."
        )


def test_convert_xof_to_eur_nominal_et_erreurs():
    eur = convert_xof_to_eur(655957)
    assert eur == 1000.0, f"655 957 XOF doit donner 1000.0 EUR, obtenu {eur!r}."
    assert convert_xof_to_eur(0) == 0.0, "0 XOF doit donner 0.0 EUR."
    assert convert_xof_to_eur(10000, rate=650.0) == 15.38, (
        "10 000 XOF à taux 650 doit donner 15.38 EUR."
    )
    assert convert_xof_to_eur(1000, rate=0.5) == 2000.0, (
        "Un taux strictement positif inférieur à 1 (0.5) doit être accepté."
    )

    with pytest.raises(TypeError):
        convert_xof_to_eur(1000, 650.0)  # type: ignore[misc]
    with pytest.raises(ValueError):
        convert_xof_to_eur(-1)
    with pytest.raises(ValueError):
        convert_xof_to_eur(1000, rate=0.0)
    with pytest.raises(ValueError):
        convert_xof_to_eur(1000, rate=-655.0)


def test_allocate_budget_nominal_et_erreurs():
    plan = allocate_budget(100000, {"loyer": 0.5, "stock": 0.35, "transport": 0.15})
    assert plan == {"loyer": 50000, "stock": 35000, "transport": 15000}, (
        f"Répartition attendue incorrecte : {plan!r}."
    )
    zero_budget = allocate_budget(0, {"loyer": 1.0})
    assert zero_budget == {"loyer": 0}, f"Un budget nul doit donner 0 : {zero_budget!r}."
    zero_ratio = allocate_budget(1000, {"loyer": 1.0, "stock": 0.0})
    assert zero_ratio == {"loyer": 1000, "stock": 0}, (
        f"Une proportion de 0.0 doit être acceptée : {zero_ratio!r}."
    )
    tiny_drift = allocate_budget(1000, {"loyer": 1.0 + 1e-7})
    assert tiny_drift == {"loyer": 1000}, (
        f"Une dérive flottante de 1e-7 doit être tolérée : {tiny_drift!r}."
    )

    with pytest.raises(ValueError):
        allocate_budget(-100, {"loyer": 1.0})
    with pytest.raises(ValueError, match="ne peut pas être vide"):
        allocate_budget(1000, {})
    with pytest.raises(ValueError):
        allocate_budget(1000, {"loyer": -0.2, "stock": 1.2})
    with pytest.raises(ValueError):
        allocate_budget(1000, {"loyer": 0.5, "stock": 0.4})


def test_format_fcfa_nominal_et_erreurs():
    assert format_fcfa(15000) == "15 000 XOF", (
        f"15000 doit être formaté en '15 000 XOF', obtenu {format_fcfa(15000)!r}."
    )
    assert format_fcfa(0, currency=" XAF ") == "0 XAF", (
        "0 XAF doit être formaté en '0 XAF' sans espaces superflus."
    )
    assert format_fcfa(1250000, currency="XAF") == "1 250 000 XAF", (
        "1250000 XAF doit être formaté en '1 250 000 XAF'."
    )

    with pytest.raises(ValueError):
        format_fcfa(-50)
    with pytest.raises(ValueError):
        format_fcfa(1000, currency="   ")
