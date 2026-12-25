"""Assemble un chapitre sans appeler Gemini : même logique que produire.assembler, plus la copie des SVG.

Usage : python assembler.py <module> <chapitre>   (depuis la racine du dépôt ai-engineer)
"""
import shutil
import sys
from pathlib import Path

RACINE = Path.cwd()
sys.path.insert(0, str(RACINE / "outils"))
sys.path.insert(0, str(RACINE / "outils" / "production"))

import produire  # noqa: E402
from _commun import Rapport  # noqa: E402

module, numero = sys.argv[1], int(sys.argv[2])
fiche = produire.lire_fiche(produire.trouver_module(module) / "fiche.md")
rapport = Rapport(f"Assemblage du chapitre {numero}")
cible = produire.assembler(fiche, numero, rapport)
dossier = produire.dossier_chapitre(fiche, numero)
assets = fiche.module / "assets"
assets.mkdir(exist_ok=True)
copies = 0
for n in [n for n in fiche.notions if n.chapitre == numero]:
    for svg in (dossier / n.id / "assets").glob("*.svg"):
        shutil.copy2(svg, assets / svg.name)
        copies += 1
print(rapport)
print(f"→ {cible} ; {copies} schéma(s) copié(s) dans {assets}")
