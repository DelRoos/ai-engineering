# Ajouté par le correcteur à la fin du conftest.py de l'apprenante : la fixture
# donne un stock vide. Un test qui l'utilise vraiment ne peut plus réussir.
# Le nom commence par « zz » : pytest garde la dernière fixture, par ordre alphabétique.
import pytest as zz_pytest


@zz_pytest.fixture(name="pharmacy_stock")
def zz_empty_stock():
    return {}
