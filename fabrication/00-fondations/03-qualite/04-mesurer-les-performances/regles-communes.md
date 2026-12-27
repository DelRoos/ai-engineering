# Règles communes du chapitre 4 « Mesurer les performances » (0.3)

Décidées par l'intégrateur le 27 décembre 2026. Essais faits ce jour avec Python 3.14.8 et 3.12.16.

**Lis aussi** `../03-deboguer/regles-communes.md`, `../02-des-tests-utiles/regles-communes.md` et
`../01-tester-avec-pytest/regles-communes.md` : relevés, gestes d'Awa, préparation identique (règle 4 du
chapitre 2), rythme et ajouts valent ici, sauf ce que ce fichier change. Les chapitres 1 à 3 sont acquis.

## Déjà enseigné : ne le réexplique pas, renvoie en une phrase

- Module 0.1 : ensembles et `in` (ch. 7), compréhensions (ch. 8), `Counter` (ch. 9), générateurs et
  `sys.getsizeof` (ch. 12), `csv.DictReader` et `with` (ch. 13). Relis le passage dont tu te sers.
- Jamais enseigné avant ce chapitre : `time.perf_counter`, `cProfile`, `tracemalloc`, `timeit`, la commande `time`.
- **Réservé au chapitre 6** : complexité, notation O, dichotomie, tri. **Au chapitre 7** : pourquoi un ensemble
  ou un dictionnaire est rapide. Ici, on **constate par la mesure** et on renvoie en une phrase.

## Relevés et sources

1. Pages déjà lues (Python 3.14, toujours `/3.14/`, jamais `/3/`) : `library/time.html` (85abca930bbed2a7),
   `library/profile.html` (11a5f34302df7268), `library/tracemalloc.html` (6930672837ac0c61),
   `library/timeit.html` (0bc7ab49fe1a9b3d), `faq/programming.html` (9434704a4186ec73, section sur la
   vitesse, à lire avec `--debut`), `library/stdtypes.html` (04dea99535d13708), `library/sys.html` ;
   man7, `time(1)` (85eadd3d47839590). Relis la page et recopie toi-même la citation. Page de plus de 30 000
   caractères : `--debut 30000`, etc. ; la licence est souvent en bas.
2. Relevés avec `/private/tmp/claude-501/s/905996829603/scratchpad/v314/bin/python`, **et** rejoués avec
   `…/scratchpad/v312/bin/python` (3.12, la version d'Ubuntu 24.04), dans
   `/private/tmp/claude-501/s/905996829603/scratchpad/ch4/<notion>/`, avec `COLUMNS=80 NO_COLOR=1
   PYTHONDONTWRITEBYTECODE=1`. Mes essais, à refaire : `…/scratchpad/ch4/ess/`. Python 3.15 range les
   profileurs autrement : ne t'en sers pas pour un relevé.
3. **Une durée n'est jamais une promesse.** Chaque durée montrée est datée, dite « sur notre machine », et le
   texte ne s'appuie que sur l'ordre de grandeur ou sur le rapport entre deux mesures de la même machine.
   Relance chaque mesure au moins trois fois ; d'autres agents travaillent sur le PC : si les valeurs
   varient beaucoup, recommence. N'arrondis pas pour embellir. Un nombre d'appels est stable, une durée non :
   dis-le. Le PC d'Awa (Core i3) est plus lent : aucun exemple ne doit dépasser environ 2 s chez nous.
4. Une sortie de `cProfile` est large : montre un extrait de quelques lignes et de 80 colonnes au plus, dis
   que c'est un extrait. Dans le texte, aucun code en ligne de plus de 35 caractères (défilement sur
   téléphone, bloquant du test visuel) : mets-le dans un bloc.

## Le programme du chapitre

`make_data.py` crée `transfers.csv` : 10 000 transferts fictifs, `random.seed(7)`, colonnes `id,client,amount`,
environ 228 Ko, 3 667 clients différents. Vérifié : même contenu en 3.12 et 3.14. Version exacte, à recopier
sans changement dans les leçons qui en ont besoin :

```python
"""Crée transfers.csv : 10 000 transferts fictifs."""

import csv
import random

random.seed(7)

with open("transfers.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["id", "client", "amount"])
    for number in range(10_000):
        client = f"C-{random.randrange(4000):04}"
        amount = random.randrange(5, 5000) * 100
        writer.writerow([f"T-{number:05}", client, amount])
```

`fees.py` : la version B, « le même qu'en leçon 1.3 ». Le bilan `day_stats.py` lit le fichier, additionne les
frais et compte les clients différents. Sa fonction lente garde les clients déjà vus dans une **liste** et teste
`client not in seen`. Mesuré : environ 0,3 à 0,4 s pour elle seule, contre 1 ms avec un ensemble ; tout le
reste prend environ 0,05 s. Une grille de frais plus chère que ça à calculer est un faux coupable : bon piège.

## Périmètres

| Leçon | Contient | Ne contient pas |
| --- | --- | --- |
| 4.1 `mesurer-temps` | Problème : « c'est lent » n'est pas une mesure ; Moussa et Mireille ne sont pas d'accord. Commande `time python day_stats.py` (`real`, `user`, `sys`), `time.perf_counter()` autour d'une étape, pourquoi pas `time.time()` (l'horloge peut être réglée) ; relancer plusieurs fois et garder la plus petite ; ce qui fausse (autres programmes, premier lancement, `print`) ; mesurer étape par étape ; mesurer avec 1 000, 2 000, 4 000 puis 8 000 lignes et regarder comment la durée grandit (constat, sans notation O) ; **faut-il accélérer ?** fixer un but avant | cProfile, timeit, mémoire, corriger la lenteur |
| 4.2 `profiler-code` | Problème : on devine mal le coupable ; mesurer chaque fonction à la main est long. `python -m cProfile -s cumtime day_stats.py`, lire `ncalls`, `tottime`, `cumtime` ; différence entre les deux derniers ; `-s tottime` ; enregistrer avec `-o` et relire avec `pstats` (court) ; le profileur ralentit : il sert à trouver, pas à chronométrer ; il montre des fonctions, pas des lignes ; le coupable est une petite boucle ; vérifier après correction (remplacer la liste par un ensemble), résultat inchangé, garder un test | flamegraph, `perf`, line_profiler, py-spy : une phrase au plus |
| 4.3 `memoire-programme` | Problème : le fichier de l'année ne tient pas dans un PC de 4 ou 8 Go. Octets, Ko, Mo ; `tracemalloc` : `start`, `get_traced_memory` (actuelle, pic), `reset_peak`, `stop` ; `sys.getsizeof` ne compte pas le contenu (vérifie ce que dit le 0.1) ; tout lire dans une liste contre traiter ligne par ligne avec un générateur : comparer les **pics** ; ce que `tracemalloc` ne voit pas ; il ralentit le programme ; `snapshot` : trouver la ligne qui prend le plus | complexité en mémoire (6.2) ; `/usr/bin/time -v` : une phrase s'il n'est pas installé par défaut |
| 4.4 `timeit` | Problème : deux versions d'une petite fonction, une seule mesure trop courte et trop variable. `python -m timeit -s "…" "…"`, lire `loops`, `best of 5`, `usec`, `msec` ; pourquoi la meilleure valeur ; la préparation dans `-s` ; `timeit.repeat` et `min` dans un script ; pièges : la mesure d'une fonction qui modifie ses données (deuxième tour déjà trié ou déjà vidé), données trop petites, comparer deux codes qui ne donnent pas le même résultat ; un gain de quelques microsecondes sur un code lancé une fois ne sert à rien | cProfile ; tableau de micro-astuces |
| 4.5 `optimiser-boucles` | Problème : la boucle est repérée, que changer ? Ordre : tests verts d'abord ; mesurer ; changer une chose ; mesurer ; garder ou annuler. Réflexes, chacun mesuré sur le fil rouge : sortir de la boucle ce qui ne change pas ; ne pas relire un fichier à chaque tour ; un ensemble ou un dictionnaire au lieu de chercher dans une liste ; un seul passage au lieu de boucles imbriquées (total par client) ; s'arrêter dès qu'on a trouvé (`break`, `any`) ; fonctions fournies (`sum`, `Counter`) : gain plus petit, dis la vraie mesure. Quand s'arrêter : but atteint, code encore lisible | notation O, NumPy (0.4), parallélisme, Cython, `lru_cache` |

Noms de fichiers : `make_data.py`, `fees.py`, `day_stats.py` (4.1, 4.2) ; 4.3 `year_total.py` ; 4.4 `labels.py` ;
4.5 `client_report.py`. Personnages : Mireille, Moussa, clients variés. Pas « Awa ».

## Sources à chercher en plus

Au moins une source autre que la doc de Python par leçon, avec sa licence : par exemple le texte de Donald
Knuth de 1974 sur l'optimisation prématurée (cite-le seulement si tu lis la page, sinon non).

## Glossaire (au journal, « Glossaire proposé » ; regarde d'abord s'il existe)

« RAM », « générateur » et « benchmark » existent. À proposer : profiler / profileur (*profiler*), goulot
d'étranglement (*bottleneck*) (4.2) ; pic de mémoire (*peak*) (4.3) ; `timeit` (4.4) ; optimiser (4.5).
`perf_counter` et `tracemalloc` sont des noms de code, pas des termes.

## Rythme

1 550 à 1 700 mots au premier jet, 1 900 au plus **mesurés par `contenu.py`** : garde une marge pour les
relectures. Défauts de `redaction.md` à relire, surtout 29 à 37. Journal : Recherche, Plan, Rédaction, table
des affirmations, « Glossaire proposé ». Aucun bloc `<Vocabulaire>`, pas d'assistant IA, pas de réseau.

## Ajouts en cours de chapitre

- **`day_stats.py`, version de départ** (créée par la 4.1, à recopier telle quelle ; `fees.py` version B à côté, `transfers.csv` créé par `make_data.py`) :

```python title="day_stats.py"
"""Bilan de la journée d'un guichet."""

import csv
import re

from fees import compute_fee


def read_transfers(path):
    """Renvoie les transferts du fichier, un dictionnaire par ligne."""
    transfers = []
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            row["amount"] = int(row["amount"])
            transfers.append(row)
    return transfers


def count_bad_ids(transfers):
    """Compte les identifiants qui ne suivent pas le modèle T-00000."""
    bad = 0
    for transfer in transfers:
        if re.fullmatch(r"T-\d{5}", transfer["id"]) is None:
            bad += 1
    return bad


def total_fees(transfers):
    """Additionne les frais de chaque transfert."""
    total = 0
    for transfer in transfers:
        total += compute_fee(transfer["amount"])
    return total


def count_clients(transfers):
    """Compte les clients différents."""
    seen = []
    for transfer in transfers:
        if transfer["client"] not in seen:
            seen.append(transfer["client"])
    return len(seen)


def main():
    """Lit le fichier du jour et affiche le bilan."""
    transfers = read_transfers("transfers.csv")
    print("Transferts :", len(transfers))
    print("Identifiants invalides :", count_bad_ids(transfers))
    print("Total des frais :", total_fees(transfers), "FCFA")
    print("Clients différents :", count_clients(transfers))


if __name__ == "__main__":
    main()
```

  Sortie, identique en 3.12 et 3.14 : `Transferts : 10000`, `Identifiants invalides : 0`,
  `Total des frais : 27394570 FCFA`, `Clients différents : 3667` (une par ligne).
  Relevé du 27 décembre 2026, 3.14 puis 3.12 : lecture 0,020 / 0,019 s ; `count_bad_ids` 0,008 / 0,007 s ;
  `total_fees` 0,003 / 0,004 s ; `count_clients` 0,35 / 0,26 s. **Faux coupables** : Moussa accuse
  `count_bad_ids` (une expression régulière relancée 10 000 fois), Mireille accuse la lecture du fichier.
  La 4.1 mesure et trouve `count_clients`, mais ne la corrige pas : c'est la 4.2 qui le fait.
- Noms pris (4.1) : `time_steps.py`, `time_sizes.py`.

- **Mémoire : relève dans un vrai terminal** (un pty, par exemple `script -q /dev/null …`), pas en sortie redirigée : le pic peut changer de 1 Ko (vu par l'expert en 4.3).
- Noms pris (4.3) : `sizes.py`, `make_five_days.py`, `five_days.csv`, `find_line.py`, `client_count.py`.
- **Le but, commun à 4.1, 4.2 et 4.5** : le bilan du soir de Mireille (moins de 10 s) est déjà atteint, rien à changer. Le guichet demande maintenant un bilan **après chaque transfert** : les quatre étapes en moins de 0,1 s au total. C'est ce second besoin qui justifie la correction de la 4.2. Le but porte sur la somme des étapes, pas sur `real`, qui compte aussi le démarrage de Python.
- `user` et `sys` de la commande `time` de Bash : source = manuel de Bash (« Bash Variables », `TIMEFORMAT`), pas `time(1)`, qui décrit un autre programme.
- Noms pris (4.4) : `labels.py`, `once.py`, `compare_labels.py`, `amounts.py`. La 4.4 passe à `timeit.repeat` le code **en texte** ; la 4.5 lui passe une fonction : elle l'explique sur place, en une phrase.
- Noms pris (4.2) : `show_profile.py`, `test_day_stats.py`, `shares.py`, `receipts.py` ; `time_steps.py` de la 4.2 a une ligne `Total` en plus de celle de la 4.1. Noms pris (4.5) : `client_report.py`, `small.csv`.
