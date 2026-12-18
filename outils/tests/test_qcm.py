"""Régressions du mode interactif hors ligne."""

from unittest.mock import patch

import pytest

from outils import qcm


def question():
    return {
        "type": "unique",
        "question": "Quelle ville ?",
        "choix": [
            {"id": "a", "texte": "Douala", "explication": "Juste. Au Cameroun."},
            {"id": "b", "texte": "Lomé", "explication": "Faux. Au Togo."},
        ],
        "bonnes_reponses": ["a"],
    }


@pytest.mark.parametrize(("answers", "success"), [
    (["2"] * 4 + ["1"], True),
    (["2"] * 3 + ["1"] * 2, False),
])
def test_seuil_apres_melange(answers, success, capsys):
    bank = {"questions": [question() for _ in range(5)], "tirage": 5, "seuil": 0.8}
    with patch("random.shuffle", side_effect=list.reverse), patch("builtins.input", side_effect=answers):
        assert qcm.passer(bank) is success, "Le seuil doit rester à quatre réponses sur cinq."
    assert "Au Togo" in capsys.readouterr().out, "Explique aussi les choix incorrects."


def test_saisie_multiple():
    with patch("builtins.input", side_effect=["", "0", "3", "2, 1"]):
        assert qcm.demander(question()["choix"], True) == {"a", "b"}, "Accepte les réponses dans le désordre."


def test_chapitre_absent():
    assert qcm.session(qcm.trouver_module("0.1"), 999) == 2, "Refuse les chapitres absents."


def test_les_objectifs_futurs_restent_bloquants_pour_le_module_complet(tmp_path):
    module = tmp_path / "module"
    module.mkdir()
    (module / "cours").mkdir()
    (module / "cours" / "01-intro.mdx").touch()
    (module / "fiche.md").write_text(
        """---
id: "0.1"
statut: brouillon
---
## Objectifs vérifiables
| Id | But | Évaluation |
| --- | --- | --- |
| O1 | Afficher | qcm |
| O2 | Lire | qcm |

## Chapitres
| N | Titre | Exercices |
| --- | --- | --- |
| 1 | Intro | 1 |
| 2 | Suite | 1 |

## Notions, dans l'ordre
| N | Id | Nom | But |
| --- | --- | --- | --- |
| 1 | premier-programme | Afficher | O1 |
| 2 | suite | Lire | O2 |
""", encoding="utf-8")
    (module / "qcm").mkdir()
    (module / "qcm" / "01-intro.yaml").touch()
    questions = [{"objectif": "O1", "notion": "premier-programme", "question": str(i)} for i in range(2)]
    with patch.object(qcm, "valider_fichier", return_value=questions):
        assert not qcm.valider(module).ok, "O2 doit encore bloquer la validation finale."
        assert qcm.valider(module, rediges=True).ok, "Le premier chapitre couvre O1."
        questions.pop()
        assert not qcm.valider(module, rediges=True).ok, "Une seule question ne suffit pas."
