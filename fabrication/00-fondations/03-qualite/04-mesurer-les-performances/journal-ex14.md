# Exercice 0.3-ex14 — Trouver le coupable

Dossier : `00-fondations/03-qualite/exercices/14-trouver-le-coupable/` ; objectif O5 ; difficulté 2.
Rédigé le 27 décembre 2026. Leçons entraînées : `mesurer-temps` (4.1), `profiler-code` (4.2). Ni réseau, ni dépendance.

## Conception

- Coopérative de cacao inventée à Daloa. Les sections ont des noms neutres (Est, Gare…), pas des noms de villages.
- Trois suspects, un argument chacun : `compute_net_weight` (la plus longue à lire), `count_by_bag_type` (double boucle
  visible, mais trois tours), `weight_by_section` (coupable : cherche la fiche de chaque membre dans une liste).
- Cause différente de la 4.2 : une recherche dans une liste de fiches, remplacée par un dictionnaire. Toute la lenteur est
  dans le corps d'une seule fonction : son `tottime` la montre, et sa correction ne touche qu'elle.
- Piège du bilan : 40 membres ont deux fiches et la première compte. Un dictionnaire rempli sans précaution donne un bilan
  rapide et faux. La règle est dans l'énoncé, et un indice traite ce cas.
- Boucle `for` écrite en entier : une compréhension aurait sa propre ligne de profil en Python 3.11.
- `count_work.py` : mesure stable du but, sur les 1 000 premières lignes des deux fichiers. Il compte pour tout le
  bilan, et ne nomme pas le coupable. `make_data.py` et lui sont seulement dans `starter/`, et ne sont pas jugés.

## Relevés

| | 3.12.16 | 3.14.8 | 3.15.0 |
| --- | --- | --- | --- |
| Données et bilan (md5) | identiques | identiques | identiques |
| Appels de `compute_net_weight` | 5 243 | 5 243 | 5 243 |
| `tottime` du coupable | 0,744 s | 0,925 s | 0,805 s |
| `tottime` suivant (`csv.py`) | 0,038 s | 0,043 s | 0,033 s |
| `real` au départ, meilleur de 3 | 1,04 s | 1,14 s | 1,04 s |
| `count_work.py`, départ puis solution | 2 029 543 / 17 735 | idem | idem |

`real` après correction (3.12) : 0,66 s, relevé à un autre moment, PC chargé : non comparable à 1,04 s.
Le nombre d'appels ne change pas après la correction ; le nom du coupable, si.

## Contrôle

1. `SLOW_FUNCTION` et `NET_WEIGHT_CALLS`, lus avec `ast`, sans exécuter le fichier. 6 000 (les pesées) est refusé.
2. `test_correction` : sept bilans calculés à la main, puis 1 000 pesées de 1 000 membres : bilan, puis travail.
   Travail = valeurs lues dans les lignes + comparaisons de textes, limite 100 000. Départ 1 519 496 ; plus petite
   version lente essayée 520 496 (codes en liste et `index`, à part de la série). Bilan et travail sont dans le même test : sinon il passerait en partie au départ.

Aucune durée jugée. Modifier une autre fonction n'est pas refusé si le bilan et le travail sont bons.

## Variantes (copies temporaires ; `variantes.py` et `muter.py` du dossier d'essai)

52 variantes conformes en 3.12.16, 3.14.8 et 3.15.0.

- Justes, 14 acceptées. Code (12) : `setdefault`, compréhension sur `reversed`, dictionnaire de fiches, `try/except KeyError`,
  poids par membre d'abord, `defaultdict`, `bisect`, fonction d'aide, index fait dans `build_report`, `print` oublié, une
  boucle par section, solution. Notes (2) : `()` après le nom ; `5_243` et types.
- Fausses, 38 refusées. Code (25) : départ, dernière fiche gagne, inconnus (3), sections à zéro, poids brut, total écrasé,
  `return` dans la boucle, dictionnaire refait à chaque tour, liste de codes et `index`, recherche mémorisée, `next`,
  `break` retiré, `!=`, boucles échangées, innocent accéléré, cache global, données coupées, humides gardées, bilan en
  dur, `read_rows` contourné, syntaxe, fonction renommée, `None`. Notes (13).
- 120 versions altérées et réponses bidon (fonctions de `check.py`, 3.15) : toutes refusées. Au premier passage,
  `// 5 → // 6` (sacs en plastique) survivait, masqué par l'arrondi : cas caché changé.

## Mesures

- `check.py --cible solution`, 10 fois de suite : 10 réussites, 2,3 à 3,4 s, charge 19 à 28, sur la
  version finale. Pas de mesure machine calme.
- Starter : 3 `failed`, aucun `passed`, aucun mot d'erreur de chargement. `ruff check` et `ruff format --check` : verts.
- **`check.py --production` : non lancé**, à la demande de l'intégrateur. Énoncé non essayé sous Ubuntu.

## Limites

- Le contrôle ne sait pas si les notes ont été lues ou devinées : l'énoncé le dit.
- Une recherche avec `index` dans une liste de codes passés par `.strip()` échappe au compteur (essayé : acceptée).
- Une boucle sans fin n'est arrêtée que par la limite de 120 s de `check.py`.
