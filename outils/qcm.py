"""QCM interactif hors ligne et validation des banques.

Usage :
    python outils/qcm.py <module> --valider
    python outils/qcm.py <fichier qcm.yaml> --valider

    python outils/qcm.py 0.1 --chapitre 2

Vérifie le schéma templates/qcm.schema.json, puis les règles hors schéma :
banque d'au moins 2 fois le tirage, au moins 2 questions par objectif, objectifs et
notions qui existent dans la fiche, identifiants uniques, clé cohérente avec les
explications, et les biais fréquents (bonne réponse toujours à la même place ou
toujours la plus longue).
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _commun import RACINE, Rapport, lire_fiche, trouver_module

try:
    import jsonschema
except ImportError:  # pragma: no cover
    jsonschema = None


def fichiers_qcm(chemin: Path) -> list[Path]:
    if chemin.is_file():
        return [chemin]
    return ([chemin / "qcm.yaml"] if (chemin / "qcm.yaml").exists() else []) + sorted((chemin / "qcm").glob("*.yaml"))


def valider_fichier(f: Path, fiche, rapport: Rapport, ids_vus: dict[str, str]) -> list[dict]:
    nom = f.relative_to(RACINE).as_posix() if f.is_relative_to(RACINE) else f.name
    try:
        donnees = yaml.safe_load(f.read_text(encoding="utf-8"))
    except yaml.YAMLError as err:
        rapport.bloquant("yaml", f"YAML illisible : {err}", nom)
        return []
    if not isinstance(donnees, dict):
        rapport.bloquant("yaml", "le fichier ne contient pas un QCM", nom)
        return []
    schema = json.loads((RACINE / "templates" / "qcm.schema.json").read_text(encoding="utf-8"))
    if jsonschema is None:
        rapport.alerte("schema", "jsonschema n'est pas installé (pip install jsonschema) : schéma non vérifié", nom)
    else:
        validateur = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
        for err in sorted(validateur.iter_errors(donnees), key=lambda e: list(e.path)):
            chemin = "/".join(str(p) for p in err.path) or "racine"
            message = err.message if len(err.message) < 200 else f"règle « {err.validator} » non respectée ({err.validator_value})"
            rapport.bloquant("schema", f"{chemin} : {message}", nom)
    questions = [q for q in donnees.get("questions") or [] if isinstance(q, dict)]
    tirage = donnees.get("tirage") or 0
    if tirage and len(questions) < 2 * tirage:
        rapport.bloquant("banque", f"{len(questions)} questions pour un tirage de {tirage} : il en faut {2 * tirage} au moins", nom)
    module = str(donnees.get("module", ""))
    if fiche and module != fiche.id:
        rapport.bloquant("module", f"module « {module} » différent de la fiche « {fiche.id} »", nom)
    chapitre = donnees.get("chapitre")
    for q in questions:
        qid = str(q.get("id", "?"))
        if qid in ids_vus:
            rapport.bloquant("id-double", f"{qid} existe déjà dans {ids_vus[qid]}", nom)
        ids_vus[qid] = nom
        if not qid.startswith(f"{module}-q"):
            rapport.bloquant("id-prefixe", f"{qid} doit commencer par « {module}-q »", nom)
        if fiche:
            if q.get("objectif") not in fiche.objectifs:
                rapport.bloquant("objectif-inconnu", f"{qid} : {q.get('objectif')} n'existe pas dans la fiche", nom)
            notions = {n.id: n for n in fiche.notions}
            notion = notions.get(q.get("notion"))
            if notion is None:
                rapport.bloquant("notion-inconnue", f"{qid} : la notion « {q.get('notion')} » n'existe pas dans la fiche", nom)
            elif q.get("objectif") not in re.findall(r"\bO[0-9]+\b", notion.objectif):
                rapport.bloquant("objectif-notion", f"{qid} : {notion.id} relève de {notion.objectif}", nom)
            elif chapitre and notion.chapitre != chapitre:
                rapport.alerte("notion-hors-chapitre", f"{qid} : la notion « {notion.id} » est du chapitre {notion.chapitre}", nom)
        choix = [c for c in q.get("choix") or [] if isinstance(c, dict)]
        ids_choix = [c.get("id") for c in choix]
        if len(set(ids_choix)) != len(ids_choix):
            rapport.bloquant("choix-double", f"{qid} : deux choix ont la même lettre", nom)
        bonnes = q.get("bonnes_reponses") or []
        for b in bonnes:
            if b not in ids_choix:
                rapport.bloquant("cle-inconnue", f"{qid} : la bonne réponse « {b} » n'est pas un choix", nom)
        for c in choix:
            explication = str(c.get("explication", "")).strip().lower()
            juste = c.get("id") in bonnes
            if juste and explication.startswith("faux"):
                rapport.bloquant("cle-contradictoire", f"{qid} : le choix {c.get('id')} est marqué juste mais son explication dit « Faux »", nom)
            if not juste and explication.startswith("juste"):
                rapport.bloquant("cle-contradictoire", f"{qid} : le choix {c.get('id')} est marqué faux mais son explication dit « Juste »", nom)
            if not explication.startswith(("juste", "faux")):
                rapport.alerte("explication", f"{qid} : l'explication du choix {c.get('id')} devrait commencer par « Juste » ou « Faux »", nom)
        textes = [str(c.get("texte", "")).strip().lower() for c in choix]
        if len(set(textes)) != len(textes):
            rapport.bloquant("choix-identiques", f"{qid} : deux choix ont le même texte", nom)
        if q.get("type") == "multiple" and "toutes" not in str(q.get("question", "")).lower():
            rapport.alerte("multiple", f"{qid} : une question à plusieurs réponses doit le dire (« Coche toutes les bonnes réponses »)", nom)
    return questions


def biais(questions: list[dict], rapport: Rapport) -> None:
    uniques = [q for q in questions if q.get("type") == "unique" and q.get("bonnes_reponses")]
    if len(uniques) >= 8:
        positions = Counter(q["bonnes_reponses"][0] for q in uniques)
        lettre, nb = positions.most_common(1)[0]
        if nb / len(uniques) > 0.5:
            rapport.alerte("biais-position", f"la bonne réponse est « {lettre} » dans {nb}/{len(uniques)} questions (l'outil mélange, mais la banque trahit l'auteur)")
        plus_longue = 0
        for q in uniques:
            choix = [c for c in q.get("choix") or [] if isinstance(c, dict)]
            if choix:
                longue = max(choix, key=lambda c: len(str(c.get("texte", ""))))
                plus_longue += longue.get("id") == q["bonnes_reponses"][0]
        if plus_longue / len(uniques) > 0.6:
            rapport.alerte("biais-longueur", f"la bonne réponse est le choix le plus long dans {plus_longue}/{len(uniques)} questions : allonge les distracteurs")
    textes = Counter(" ".join(str(q.get("question", "")).lower().split()) for q in questions)
    for texte, nb in textes.items():
        if nb > 1:
            rapport.alerte("question-double", f"question posée {nb} fois : « {texte[:80]} »")


def valider(chemin: Path, rediges: bool = False) -> Rapport:
    module = chemin if chemin.is_dir() else next((p for p in chemin.parents if (p / "fiche.md").exists()), None)
    fiche = lire_fiche(module / "fiche.md") if module and (module / "fiche.md").exists() else None
    rapport = Rapport(f"QCM {fiche.id if fiche else chemin.name}")
    fichiers = fichiers_qcm(chemin)
    if not fichiers:
        rapport.bloquant("qcm-absent", "aucun qcm.yaml ni dossier qcm/ dans ce module")
        return rapport
    ids_vus: dict[str, str] = {}
    toutes: list[dict] = []
    for f in fichiers:
        toutes += valider_fichier(f, fiche, rapport, ids_vus)
    biais(toutes, rapport)
    if toutes and sum(q.get("difficulte") == 3 for q in toutes) / len(toutes) < 0.1:
        rapport.alerte("analyse", "Moins de 10 % de questions de niveau 3, vise environ 20 %.")
    if fiche and chemin.is_dir():
        par_objectif = Counter(q.get("objectif") for q in toutes)
        objectifs = set(fiche.objectifs)
        if rediges and fiche.meta.get("statut") == "brouillon" and (module / "cours").is_dir():
            chapitres = {int(f.name.split("-")[0]) for f in (module / "cours").glob("[0-9][0-9]-*.mdx")}
            attendus = {c.numero for c in fiche.chapitres}
            if chapitres and chapitres < attendus:
                notions = [n for n in fiche.notions if n.chapitre in chapitres]
                objectifs = {o for n in notions for o in re.findall(r"\bO[0-9]+\b", n.objectif)}
                comptes = Counter(q.get("notion") for q in toutes)
                for n in notions:
                    if comptes[n.id] < 2:
                        rapport.bloquant("notion-peu-evaluee", f"{n.id} : deux questions attendues")
                rapport.alerte("brouillon", f"{len(chapitres)}/{len(attendus)} chapitres rédigés. Validation partielle.")
        for o in sorted(objectifs):
            if par_objectif.get(o, 0) < 2:
                rapport.bloquant("objectif-peu-evalue", f"{o} : {par_objectif.get(o, 0)} question(s), 2 au moins")
        evaluees = {q.get("notion") for q in toutes}
        absentes = [n.id for n in fiche.notions if n.id not in evaluees]
        if absentes:
            rapport.info("notions-sans-question", f"{len(absentes)} notion(s) sans question : {', '.join(absentes[:10])}")
    rapport.info("bilan", f"{len(toutes)} question(s) dans {len(fichiers)} fichier(s)")
    return rapport


def demander(choix: list[dict], multiple: bool) -> set[str]:
    while True:
        raw = input("Numéros séparés par des espaces > " if multiple else "Numéro > ")
        nums = raw.replace(",", " ").split()
        if (nums and (multiple or len(nums) == 1)
                and all(n in {str(i + 1) for i in range(len(choix))} for n in nums)):
            return {choix[int(n) - 1]["id"] for n in nums}
        print("Entre les numéros affichés. Une réponse suffit pour un choix unique.")


def passer(banque: dict) -> bool:
    questions = random.sample(banque["questions"], banque["tirage"])
    score = 0
    for i, question in enumerate(questions, 1):
        print(f"\n{i}/{len(questions)}  {question['question'].strip()}")
        choix = list(question["choix"])
        random.shuffle(choix)
        for n, option in enumerate(choix, 1):
            print(f"  {n}. {option['texte']}")
        reponse = demander(choix, question["type"] == "multiple")
        juste = reponse == set(question["bonnes_reponses"])
        score += int(juste)
        print("Bonne réponse !" if juste else "À revoir.")
        for n, option in enumerate(choix, 1):
            print(f"  {n}. {option['explication']}")
    acquis = score / len(questions) >= banque["seuil"]
    print(f"\n{score}/{len(questions)} ({score / len(questions):.0%})")
    print("Seuil atteint." if acquis else "Revois les explications et réessaie.")
    return acquis


def session(chemin: Path, chapitre: int | None) -> int:
    fichiers = fichiers_qcm(chemin)
    if not fichiers:
        print("Aucun QCM disponible. Pour le module 0.0, lance le diagnostic.")
        return 2
    banques = {}
    for fichier in fichiers:
        rapport = valider(fichier)
        if not rapport.ok:
            rapport.afficher(True)
            return 2
        banque = yaml.safe_load(fichier.read_text(encoding="utf-8"))
        numero = banque.get("chapitre", 0)
        if numero in banques:
            print("Deux banques désignent le même chapitre.")
            return 2
        banques[numero] = banque
    if chapitre is None and len(banques) > 1:
        for numero, banque in banques.items():
            print(f"{numero}. {banque['titre']} ({banque['tirage']} questions)")
        while True:
            choix = input("Choisis le numéro du chapitre à travailler > ").strip()
            if choix in {str(n) for n in banques}:
                chapitre = int(choix)
                break
            print("Choisis un chapitre disponible.")
    numero = chapitre if chapitre is not None else next(iter(banques))
    if numero not in banques:
        print("Ce chapitre ne dispose pas encore de QCM.")
        return 2
    banque = banques[numero]
    if numero:
        print("Entraînement sur ce chapitre. Ce résultat seul ne valide pas le module.")
    return 0 if passer(banque) else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("chemin")
    parser.add_argument("--valider", action="store_true", help="valide le QCM au lieu de le faire passer")
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--chapitre", type=int, help="passer le QCM de ce chapitre")
    parser.add_argument("--rediges", action="store_true", help="en brouillon, contrôler chaque notion des chapitres rédigés")
    args = parser.parse_args()
    if args.rediges and not args.valider:
        parser.error("--rediges exige --valider")
    chemin = Path(args.chemin)
    if chemin.suffix not in (".yaml", ".yml"):
        chemin = trouver_module(args.chemin)
    if not chemin.exists():
        parser.error("Fichier introuvable. Vérifie le chemin du QCM.")
    if not args.valider:
        try:
            return session(chemin.resolve(), args.chapitre)
        except (EOFError, KeyboardInterrupt):
            print("\nSéance interrompue. Tu peux recommencer quand tu veux.")
            return 2
    if args.chapitre is not None:
        parser.error("Pour valider un seul chapitre, indique le chemin de son fichier YAML.")
    rapport = valider(chemin.resolve(), rediges=args.rediges)
    rapport.afficher(args.details)
    return 0 if rapport.ok else 1


if __name__ == "__main__":
    sys.exit(main())
