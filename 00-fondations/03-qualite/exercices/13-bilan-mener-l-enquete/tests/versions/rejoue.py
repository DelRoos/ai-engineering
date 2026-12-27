"""Plugin de pytest : rejoue chaque test de l'apprenante avec chaque version de shop.py.

Un seul lancement de pytest suffit ainsi pour toutes les versions.
"""

import pytest
import shop


@pytest.fixture(autouse=True, params=shop.VERSIONS, ids="version:{}".format)
def shop_version(request):
    """Choisit la version qui répond pendant ce test, et la remet à neuf."""
    shop.reset(request.param)
    yield
    shop.reset("juste")
