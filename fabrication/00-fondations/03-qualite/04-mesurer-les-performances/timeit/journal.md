# Journal de fabrication — `0.3/timeit`

## Recherche — 27 décembre 2026

### Décisions
- Trois pages citées, lues dans `fabrication/pages/` : Python 3.14 « timeit » et « Programming FAQ », pyperf « pyperf commands » (la source hors documentation de Python, licence MIT d'après le dépôt GitHub du projet).
- La page « timeit » de Python 3.12 et « Analyze benchmark results » de pyperf ont été lues sans être citées. Une recherche en anglais, une en français.

### Écarté
- Listes de diffusion de Python sur « minimum ou moyenne » : avis de développeurs, lus seulement dans les résultats de recherche.
- La doc de timeit en français : vue dans les résultats, non lue.

### Doutes
- La page de pyperf dit que timeit ne fait que 3 mesures. C'est dépassé : 5 depuis Python 3.7, selon la doc de Python. Ce point n'est pas repris.

## Extraction — 27 décembre 2026

### Décisions
- 17 faits. f14 et f17 ne sont pas employés dans le texte.

### Doutes
- « La préparation tourne avant chaque série » : la doc le dit en deux phrases (f9 et f10). Vérifié avec `-n 2 -r 3` et deux `print` : préparation, tour, tour, trois fois (`audits/releves/05`).

## Plan — 27 décembre 2026

### Décisions
- Le problème vient d'une mesure réelle : avec un seul appel, l'ordre change le gagnant. Il est plus fort qu'une simple mise en garde.
- Le gain est donné tel que mesuré (environ 2,3 fois), puis ramené à 7 ms par jour : la conclusion est qu'il ne compte pas.

### Écarté
- Un tableau de micro-astuces, le ramasse-miettes, `Timer`, `autorange`, `-p`.
- Pourquoi un ensemble est rapide : chapitre 7, une phrase de renvoi.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8 et 3.12.16, `COLUMNS=80 NO_COLOR=1 PYTHONDONTWRITEBYTECODE=1`. Aucun chemin dans la leçon ; dans les relevés, les chemins sont remplacés.
- **Le PC des relevés a été très chargé, puis bridé par la chaleur** (`pmset -g therm` : vitesse limitée à 23 à 41 %). Les durées ont doublé ou plus. Les blocs de la leçon viennent donc de trois moments, un seul par exemple :
  - commandes, script et tableau du mini-exercice 2 : 16 h 18 à 16 h 20, PC calme (relevé 02, recopié de l'affichage) ;
  - appel unique : 16 h 55, juste après une sonde à 1,4 microseconde (relevé 01, premier lancement de chaque ordre) ;
  - tri : série de 16 h 34, processeur bridé (relevé 03, troisième passage). Un essai au calme à 16 h 20, avec la liste écrite dans `-s`, donnait 83,7 usec, 1,75 msec et 1,71 msec : même conclusion, écart de 21 fois au lieu de 18.
- Les rapports sont restés du même ordre dans toutes les séries, même chargées : boucle contre virgules, de 1,6 à 2,9.
- « `format_loop` est passée à 25 microsecondes » : relevé 04 (25,1 puis 24,7).
- Le texte ne donne pas de durée pour 3.12, seulement « mêmes ordres de grandeur ».

### Écarté
- `python -m timeit -v` : sortie longue, peu utile ici.
- Conseiller de brancher le PC : aucune source lue.

### Doutes
- « La première appelée semble payer une mise en route » : déduction, écrite comme telle.
- Rien n'a été relevé sous Ubuntu, ni sur un PC de type Core i3.
- L'ordre ne change le gagnant qu'avec 3.14. Avec 3.12, l'écart change (presque nul dans le premier ordre, de 23 à 55 % dans l'autre), avec une mesure aberrante sur trois au relevé 03 (55,5 microsecondes pour `format_comma`). La leçon dit seulement que l'ordre change le résultat.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Sorties relevées… », « Le gagnant a changé… » | relevé 01 |
| « Avec Python 3.12, nous avons vu les deux presque à égalité… » | relevé 3.12 n° 03 |
| « Le module timeit, livré avec Python… » | f1 |
| « Ce nombre est choisi pour qu'une série dure… » | f2, f3 |
| « timeit garde la plus rapide », « divisée par le nombre de tours » | f4 |
| Tableau des unités, `-u usec` | f5 |
| « Les séries longues viennent en général… » | f6, f7 |
| « La préparation, elle, n'est pas chronométrée » | f8 |
| « Sans `-s`, l'import serait refait à chaque tour » | relevé 03 (2,17 contre 1,07 usec) |
| « `format_loop` est passée à 25 microsecondes » | relevé 04 |
| « 585, 551 puis 537 nanosecondes » | relevé 02 |
| « Si un avertissement contient `likely unreliable`… » | relevé 3.12 n° 04 ; même texte dans le code de timeit 3.14 |
| « L'outil pyperf affiche plutôt la moyenne… » | f16 |
| « `timeit.repeat` renvoie la liste des durées… » | f10 |
| « Sans lui, chaque série fait un million de tours » | f12, f13 |
| « `globals()`… », `NameError` | f11 ; essayé en 3.14 et 3.12 |
| « cherche d'abord l'endroit qui prend du temps » | f15 |
| « `.sort()` semble 18 fois plus rapide »… « environ 70 microsecondes » | relevé 03 |
| « elle ne tourne pas avant chaque tour » | f9 ; relevé 05 |
| « `IndexError: pop from empty list` » | essayé en 3.14 et 3.12 |
| « `20 0 FCFA` », « juste pour 125 125 », la plus rapide des trois | relevé 03 ; essayé |
| « AttributeError… », `python -m timeit` échoue aussi | relevés 03 (3.14 et 3.12) |
| Mini-exercice 1 | valeurs inventées, annoncées |
| Mini-exercice 2 | relevé 02 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| timeit | A | — | Module livré avec Python qui répète un petit code des milliers de fois pour mesurer la durée d'un seul tour | « taïm-it » | 0.3 |
| microseconde (la) | B | *microsecond* | Un millionième de seconde ; s'écrit `usec` dans la sortie de timeit | — | 0.3 |
| préparation (d'une mesure) (la) | B | *setup* | Code lancé avant une mesure pour créer ce dont elle a besoin, sans être chronométré | — | 0.3 |

## Corrections — 27 décembre 2026 (relecture expert)

- Points 1 à 9 et 11 appliqués, aucun refusé. Point 10 : gras retiré dans la leçon ; les entrées du glossaire sont laissées à l'intégrateur.
- Point 1 : l'introduction dit « sur le même PC », et le changement de gagnant est annoncé pour Python 3.14 seulement. « Le plus souvent » est ajouté au texte proposé, à cause de la mesure aberrante du relevé 3.12 n° 03.
- Point 4 : la forme avec une fonction, employée par la leçon 4.5, est à expliquer dans la 4.5.
- Point 7 : la part de la chaleur dans le relevé 04 n'est pas mesurée, d'où « peut-être ».
- Point 11 : la quatrième barre a un petit bout rayé ; le contour vert entoure la barre entière. Image regardée.
- `mv` sur un fichier existant : essai de l'expert, code 0 et aucun message.
- Aucune nouvelle durée relevée : PC chargé et ralenti. Un script de relevé est prêt, hors du dépôt.
