"""Plugin pytest : fait croire aux tests de l'apprenante qu'on est un autre jour.

Il est copié à côté de fines.py, avec jour.txt (le jour choisi). Il change la date du
programme, jamais celle du PC. Il note aussi, dans observations.txt, les tests qui :
- lancent la vraie fonction get_today (« vraie-date ») ;
- laissent fines.py modifié après eux (« pas-remis »).
"""

import datetime
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DAY = datetime.date.fromisoformat((HERE / "jour.txt").read_text(encoding="utf-8"))
NOTES = HERE / "observations.txt"
ORIGINAL = {}

RealDate = datetime.date
RealDatetime = datetime.datetime


def note(kind, test_id):
    """Ajoute une ligne à observations.txt."""
    name = test_id.split("::")[-1].split("[")[0]
    with NOTES.open("a", encoding="utf-8") as file:
        file.write(f"{kind}\t{name}\n")


class FakeDate(RealDate):
    """Une date normale, sauf que today() donne le jour choisi."""

    @classmethod
    def today(cls):
        # pytest range ici le test en cours : « test_fines.py::test_last_free_day (call) ».
        test_id = os.environ.get("PYTEST_CURRENT_TEST", "").rsplit(" (", 1)[0]
        caller = sys._getframe(1).f_globals.get("__name__")
        if test_id and caller == "fines":
            note("vraie-date", test_id)
        return cls(DAY.year, DAY.month, DAY.day)


class FakeDatetime(RealDatetime):
    """Un instant normal, sauf que today() et now() tombent le jour choisi."""

    @classmethod
    def now(cls, tz=None):
        return cls.combine(DAY, RealDatetime.now(tz).timetz())

    @classmethod
    def today(cls):
        return cls.now()


# Les messages d'erreur gardent ainsi les noms habituels.
FakeDate.__name__ = FakeDate.__qualname__ = "date"
FakeDatetime.__name__ = FakeDatetime.__qualname__ = "datetime"
FakeDate.__module__ = FakeDatetime.__module__ = "datetime"
datetime.date = FakeDate
datetime.datetime = FakeDatetime


def pytest_collection():
    """Garde le contenu de fines.py avant de lire les tests."""
    import fines

    ORIGINAL.update(vars(fines))


def restore():
    """Remet fines.py comme au départ. Renvoie True s'il était modifié."""
    module = vars(sys.modules["fines"])
    changed = [
        name for name, value in ORIGINAL.items() if module.get(name) is not value
    ]
    module.update(ORIGINAL)
    return bool(changed)


def pytest_collection_finish():
    if restore():
        note("pas-remis", "partout")


def pytest_runtest_logfinish(nodeid):
    if restore():
        note("pas-remis", nodeid)
