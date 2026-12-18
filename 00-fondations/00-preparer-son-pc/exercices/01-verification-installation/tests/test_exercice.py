"""Distingue une panne réelle des réponses à l’exercice."""

import sys
from pathlib import Path

from diagnostic import problems

# isort: split
from exercice import observations

EXERCISE = Path(__file__).resolve().parents[1]


def test_installation_et_observations():
    errors = problems(EXERCISE.parents[3])
    assert not errors, " ".join(errors)
    assert observations.get("version") == sys.version.split()[0], (
        "Recopie le numéro complet donné par le diagnostic dans starter/observations.txt."
    )
    assert observations.get("editeur") == "README.md", (
        "Ouvre le fichier d’accueil du dépôt dans VS Code et recopie son nom exact."
    )
    assert observations.get("erreur") == "NameError", (
        "Observe la dernière ligne du message fictif et recopie le type avant les deux-points."
    )
    assert observations.get("materiel") == "prêt", (
        "Vérifie le matériel du chapitre 1 et complète la ligne materiel dans observations.txt."
    )
