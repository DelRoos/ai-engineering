"""Tests de l'exercice « Mettre à jour la file des commandes »."""

import pytest
from exercice import add_urgent_order, cancel_order, serve_next


def test_add_urgent_order_nominal():
    queue = ["Awa", "Moussa"]
    result = add_urgent_order(queue, "Aminata")
    assert result is None, "add_urgent_order doit modifier la liste sur place et renvoyer None."
    assert queue == ["Aminata", "Awa", "Moussa"], (
        f"Après ajout urgent de 'Aminata', attendu ['Aminata', 'Awa', 'Moussa'], obtenu {queue!r}."
    )


def test_add_urgent_order_file_vide():
    queue: list[str] = []
    add_urgent_order(queue, "Binta")
    assert queue == ["Binta"], f"Sur une file vide, attendu ['Binta'], obtenu {queue!r}."


def test_add_urgent_order_nom_vide():
    queue = ["Awa"]
    with pytest.raises(ValueError):
        add_urgent_order(queue, "")
    assert queue == ["Awa"], "La file ne doit pas être modifiée si le nom est vide."


def test_serve_next_nominal():
    queue = ["Cheikh", "Diarra", "Koffi"]
    served = serve_next(queue)
    assert served == "Cheikh", f"Attendu le premier client 'Cheikh', obtenu {served!r}."
    assert queue == ["Diarra", "Koffi"], (
        f"Après service, il doit rester ['Diarra', 'Koffi'], obtenu {queue!r}."
    )


def test_serve_next_vide():
    with pytest.raises(ValueError):
        serve_next([])


def test_cancel_order_present_et_doublon():
    queue = ["Salif", "Nadia", "Salif"]
    removed = cancel_order(queue, "Salif")
    assert removed is True, "cancel_order doit renvoyer True quand le client est présent."
    assert queue == ["Nadia", "Salif"], (
        f"Seule la première occurrence de 'Salif' doit être retirée, obtenu {queue!r}."
    )


def test_cancel_order_absent():
    queue = ["Nadia", "Oumar"]
    removed = cancel_order(queue, "Zainab")
    assert removed is False, "cancel_order doit renvoyer False quand le client est absent."
    assert queue == ["Nadia", "Oumar"], (
        f"La file ne doit pas changer quand le client est absent, obtenu {queue!r}."
    )
