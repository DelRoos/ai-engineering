"""Prépare la relecture expert d'une leçon : chaque phrase sourcée face aux citations de sa source.

Pour chaque phrase qui porte un renvoi [^id], le tableau donne les deux faits de cette source dont
la citation ressemble le plus à la phrase. L'expert compare la phrase et la citation sans fouiller
les pages. Le fichier liste aussi les termes en gras absents du glossaire et les sorties de
commandes qui ne disent pas quand elles ont été relevées.

Usage :
    python outils/production/tableau_faits.py <dossier de la leçon dans le dossier `fabrication/`>

Écrit <dossier>/audits/tableau-faits.md et affiche son chemin.
"""

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _commun import lire_yaml  # noqa: E402
from sources import mots, normaliser, prose  # noqa: E402

RACINE = Path(__file__).resolve().parents[2]
VIDES = set("le la les un une des de du d l à au aux et ou en dans sur pour par avec sans ce cette ces "
            "est sont a ont qui que quoi ne pas plus se sa son ses ton ta tes il elle ils elles on "
            "the a an of to in is are and or for with by on it this that be as".split())


def sans_accents(texte: str) -> str:
    return unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode()


def proximite(phrase: str, citation: str) -> float:
    a = {m for m in mots(phrase) if m not in VIDES and len(m) > 2}
    b = {m for m in mots(citation) if m not in VIDES and len(m) > 2}
    return len(a & b) / max(1, len(a))


def cellule(texte: str, n: int = 220) -> str:
    texte = " ".join(texte.split()).replace("|", "\\|")
    return texte if len(texte) <= n else texte[: n - 1] + "…"


def termes_glossaire() -> set[str]:
    texte = (RACINE / "docs" / "glossaire.md").read_text(encoding="utf-8")
    termes = set()
    for ligne in texte.splitlines():
        if not ligne.startswith("| ") or ligne.startswith(("| Terme", "| ---")):
            continue
        colonnes = [c.strip() for c in ligne.strip("|").split("|")]
        for morceau in re.split(r",|\(", colonnes[0] + "," + colonnes[2]):
            mot = sans_accents(re.sub(r"[*`'’]|\b(le|la|les|l|un|une)\b", " ", morceau.lower())).strip(" ),.")
            if mot:
                termes.add(" ".join(mot.split()))
    return termes


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    dossier = Path(sys.argv[1])
    lecon = (dossier / "lecon.mdx").read_text(encoding="utf-8")
    donnees = lire_yaml(dossier / "sources.yaml") or {}
    faits_par_source: dict[str, list[dict]] = {}
    for f in donnees.get("faits") or []:
        faits_par_source.setdefault(str(f.get("source")), []).append(f)

    consigne = ("Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. "
                "Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).")
    lignes = ["# Tableau des faits — " + dossier.name, "", consigne, "",
              "| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |",
              "| --- | --- | --- | --- | --- | --- |"]
    corps = lecon.split("</Notion>")[0]
    n = 0
    for phrase in re.split(r"(?<=[.!?])\s+", prose(corps).replace("\n", " ")):
        renvois = re.findall(r"\[\^([^\]\s]+)\]", phrase)
        if not renvois:
            continue
        texte = re.sub(r"\[\^[^\]]+\]", "", phrase)
        for sid in dict.fromkeys(renvois):
            candidats = sorted(faits_par_source.get(sid, []),
                               key=lambda f: proximite(texte, str(f.get("citation", "")) + " " + str(f.get("affirmation", ""))),
                               reverse=True)[:2]
            n += 1
            if not candidats:
                lignes.append(f"| {n} | {cellule(texte)} | `{sid}` | — | aucune citation pour cette source | 0 |")
            for k, f in enumerate(candidats):
                score = proximite(texte, str(f.get("citation", "")) + " " + str(f.get("affirmation", "")))
                debut = f"| {n} | {cellule(texte)} | `{sid}`" if k == 0 else "| | | "
                lignes.append(f"{debut} | {f.get('id')} | {cellule(str(f.get('citation', '')))} | {score:.0%} |")

    glossaire = termes_glossaire()
    # Bold labels that open a paragraph (« **Symptôme** : ») are not terms.
    sans_etiquettes = re.sub(r"^\*\*[^*\n]+\*\*\s*:", "", corps, flags=re.MULTILINE)
    gras = dict.fromkeys(m.strip() for m in re.findall(r"\*\*([^*\n]{4,40})\*\*", sans_etiquettes))
    absents = [g for g in gras if not re.search(r"\d|:", g)
               and sans_accents(normaliser(g)).strip(" .") not in glossaire]
    lignes += ["", "## Termes en gras absents du glossaire", ""]
    lignes += [f"- {g}" for g in absents] or ["- aucun"]

    sorties = []
    for m in re.finditer(r"```(bash|sh|console)[^\n]*\n.*?```\s*\n+([^\n]*\n){0,3}?```text", corps, flags=re.DOTALL):
        avant = corps[max(0, m.start() - 400):m.end()]
        if not re.search(r"relev|extrait|varient", avant, flags=re.IGNORECASE):
            sorties.append(corps[:m.start()].count("\n") + 1)
    lignes += ["", "## Sorties de commande sans date de relevé", ""]
    lignes += [f"- lecon.mdx:{x}" for x in sorties] or ["- aucune"]

    sortie = dossier / "audits" / "tableau-faits.md"
    sortie.parent.mkdir(exist_ok=True)
    sortie.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print(f"{n} renvoi(s) mis face à leurs citations ; {len(absents)} terme(s) hors glossaire ; "
          f"{len(sorties)} sortie(s) sans date → {sortie}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
