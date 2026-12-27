"""Prend la place de fees.py et note quel test demande les frais de quel montant."""

import os
from pathlib import Path

import real_fees
from real_fees import *

CALLS = Path(__file__).with_name("calls.txt")


def compute_fee(amount):
    """Note l'appel dans calls.txt, puis laisse real_fees.py répondre."""
    # pytest range ici le test en cours : « test_fees.py::test_fee[500-50] (call) ».
    test_id = os.environ.get("PYTEST_CURRENT_TEST", "").rsplit(" (", 1)[0]
    with CALLS.open("a", encoding="utf-8") as file:
        file.write(f"{amount!r}\t{test_id}\n")
    return real_fees.compute_fee(amount)
