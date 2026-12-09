"""Tests de l'exercice « Valider la saisie en caisse »."""

import pytest
from exercice import ask_positive_quantity, ask_yes_no


def test_ask_positive_quantity_apres_erreurs(monkeypatch, capsys):
    answers = iter(["", "abc", "-2", "0", "21", " 15 "])
    seen_prompts = []

    def fake_input(prompt: str) -> str:
        seen_prompts.append(prompt)
        return next(answers)

    monkeypatch.setattr("builtins.input", fake_input)
    result = ask_positive_quantity(20)
    captured = capsys.readouterr()

    assert result == 15, f"Attendu 15 après saisies invalides, obtenu {result!r}."
    assert len(seen_prompts) == 6, (
        f"La fonction devait redemander 6 fois (5 erreurs + 1 valide), obtenu {len(seen_prompts)} appels."
    )
    assert "20" in seen_prompts[0], (
        f"Le message de input() doit mentionner max_quantity (20), obtenu {seen_prompts[0]!r}."
    )
    assert captured.out.strip() != "", (
        "Un message d'erreur doit être affiché quand la saisie est invalide."
    )


def test_ask_positive_quantity_bornes(monkeypatch):
    answers = iter(["2", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    assert ask_positive_quantity(1) == 1, "La borne 1 doit être acceptée quand max_quantity=1."

    answers_default = iter(["51", "50"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers_default))
    assert ask_positive_quantity() == 50, (
        "La valeur par défaut max_quantity=50 doit accepter 50 et rejeter 51."
    )


def test_ask_positive_quantity_max_invalide():
    for bad_max in (0, -5):
        with pytest.raises(ValueError):
            ask_positive_quantity(bad_max)


def test_ask_yes_no_nominal_et_erreurs(monkeypatch, capsys):
    answers = iter(["", "oui", "x", " O "])
    seen_prompts = []

    def fake_input(prompt: str) -> str:
        seen_prompts.append(prompt)
        return next(answers)

    monkeypatch.setattr("builtins.input", fake_input)
    result = ask_yes_no("Nouvelle vente ? ")
    captured = capsys.readouterr()

    assert result == "o", f"Pour ' O ', attendu 'o', obtenu {result!r}."
    assert seen_prompts == ["Nouvelle vente ? "] * 4, (
        f"Le prompt passé à input() doit être conservé, obtenu {seen_prompts!r}."
    )
    assert captured.out.strip() != "", (
        "Un message d'erreur doit être affiché quand la réponse n'est pas 'o' ou 'n'."
    )


def test_ask_yes_no_non(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "  N ")
    assert ask_yes_no() == "n", "Pour '  N ', attendu 'n'."
