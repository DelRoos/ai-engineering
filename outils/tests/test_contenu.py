"""Régressions du contrôle des images dans les cours."""

import pytest

from outils import contenu

Rapport = contenu.Rapport
BADGE = "![Tests](https://github.com/compte/depot/actions/workflows/tests.yml/badge.svg)"


def codes_images(texte, base):
    rapport = Rapport("test")
    contenu.verifier_notion(texte, "notion", rapport, "lecon.mdx")
    contenu.verifier_images(texte, base, rapport, "lecon.mdx")
    return {c.code for c in rapport.constats if c.code.startswith("image-")}


@pytest.mark.parametrize("texte", [f"```markdown\n{BADGE}\n```\n", f"Écris `{BADGE}` ici.\n"])
def test_image_dans_du_code_ignoree(texte, tmp_path):
    assert codes_images(texte, tmp_path) == set(), "Une image montrée dans du code n'est pas une image du cours."


def test_vraie_image_toujours_controlee(tmp_path):
    attendu = {"image-sans-alt", "image-chemin", "image-absente"}
    assert codes_images(f"{BADGE}\n", tmp_path) == attendu, "Une image hors du code reste contrôlée."
