"""Fixture partagée par test_remove.py et test_total.py."""

import pytest


@pytest.fixture
def pharmacy_stock():
    """Le stock du matin, neuf pour chaque test."""
    return {"aspirine": 30, "vitamine C": 18, "pansements": 7}
