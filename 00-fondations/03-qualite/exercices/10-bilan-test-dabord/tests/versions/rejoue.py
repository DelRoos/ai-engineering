"""Plugin de pytest : rejoue chaque test de l'apprenante avec chaque version de ride.py.

Un seul lancement de pytest suffit ainsi pour toutes les versions.
"""

import pytest
import ride


@pytest.fixture(autouse=True, params=ride.CHANGES, ids="version:{}".format)
def ride_version(request):
    """Choisit la version qui répond pendant ce test."""
    ride.version = request.param
    yield
    ride.version = "juste"
