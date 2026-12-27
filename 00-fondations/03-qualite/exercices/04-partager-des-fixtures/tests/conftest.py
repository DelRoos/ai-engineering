"""Vérifie le choix du dossier à tester : starter/ (par défaut) ou solution/.

La variable d'environnement CHECK_TARGET vaut « starter » ou « solution ».
Ici, on n'ajoute pas ce dossier à sys.path : il contient le conftest.py de
l'apprenante, qui ne sert que dans la copie où ses tests sont lancés.
"""

import os

TARGET = os.environ.get("CHECK_TARGET", "starter")
if TARGET not in {"starter", "solution"}:
    raise ValueError(
        f"CHECK_TARGET doit valoir 'starter' ou 'solution', pas {TARGET!r}"
    )
