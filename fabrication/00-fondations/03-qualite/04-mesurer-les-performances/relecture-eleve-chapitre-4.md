**Relecture élève (Awa), chapitre 4 du module 0.3, avec les exercices 14 et 15**

Fichier relu : `00-fondations/03-qualite/cours/04-mesurer-les-performances.mdx`

Aucun blocage bloquant. Les exemples lancés marchent, les résultats (bilans, totaux, comptes) sont identiques à ceux du cours, et les leçons préviennent bien des écarts de durée. Je n'ai modifié ni commité aucun fichier du dépôt. La machine était très chargée (load average entre 12 et 31), mes durées sont donc 2 à 5 fois celles du cours.

## Blocages

### Bloquant
Aucun.

### Important
- **L1974, leçon 4.5** : « Elle dépasse encore ? Refais le profil : la lecture du fichier est sans doute devenue l'étape la plus longue. »
  - Sur le fichier entier j'obtiens 0,125 à 0,14 s, donc le but de 0,1 s est manqué. Je refais le profil (`-s tottime`), et `csv.py:112(__next__)` arrive en tête. Je ne sais pas quoi faire ensuite : ai-je réussi, faut-il accélérer la lecture ?
  - La leçon 4.2 (L777) gère très bien ce cas (« Ta correction est quand même réussie »).
  - Correction proposée : « Si la lecture du fichier (`read_transfers` et `csv.py`) est en tête, ta correction est réussie : arrête-toi là. Cette leçon ne te demande pas d'accélérer la lecture. »

### Mineur
- **L44, cadre** : « Dans les trois exercices, tu reçois un programme… » Le chapitre ne dit ni où ils sont ni après quelle leçon les faire. Si la plateforme ne l'affiche pas, ajouter le dossier de chacun et la leçon après laquelle le faire.
- **Exercice 14 placé après la 4.2** : remplacer une boucle intérieure par un dictionnaire n'est pratiqué qu'en 4.5 (L1914). La 4.2 ne montre que liste vers ensemble. C'est faisable avec le module 0.1 et l'indice 2, mais il vaut mieux le proposer après la 4.5, ou ajouter en 4.2 une phrase qui renvoie au dictionnaire.
- **`ENONCE.md` L15 des exercices 14 et 15** : « O5 — choisir la bonne structure de données ». La L18 du cours dit que ce point vient au chapitre 7, ce qui me fait croire qu'il me manque une leçon. Reformuler, par exemple « accélérer un programme (ou réduire sa mémoire) sans changer son résultat ».
- **L1705, leçon 4.5** : « celui de la leçon 4.1 : moins de 0,1 s ». Ce but portait sur les quatre étapes d'un autre bilan. Écrire « le même but chiffré qu'en 4.1 ».
- **L1853, leçon 4.5** : la commande `cProfile` n'a pas de `| head -20`. La sortie est longue et les premières lignes défilent. Ajouter `| head -20`.
- **L621 et L677, leçon 4.2** : avec Python 3.12, je lis `csv.py:112` au lieu de 173, 134575 appels au lieu de 134563, et « 175 to 6 » au lieu de 180. Ajouter « ces numéros changent avec la version de Python ».
- **L1204 à L1218, leçon 4.3** : après le remplacement dans `find_line.py`, aucune sortie attendue n'est donnée. Je lis `ligne 13 : 1.84 Mo`, puis les lignes 12 et 14. Montrer cette sortie, et dire que les 1,84 Mo restants sont la liste `amounts`.
- **L2055, leçon 4.5** : `repeat=5` apparaît dans `gains.py` sans explication. Ajouter « `repeat=5` : cinq séries ».
- **L2299, Vocabulaire** : *snapshot* (L1167) et *buffer* (L1155) sont introduits dans le texte mais absents du tableau.

## Sorties différentes de celles du cours

| Leçon | Cours | Chez moi (3.12) | Le cours prévient ? |
| --- | --- | --- | --- |
| 4.1 `time` | real 0,665 s | 1,89 s | oui |
| 4.1 étapes | Clients 0,44 s, Lecture 0,026 s | 1,5 à 1,9 s et 0,10 à 0,21 s | oui |
| 4.2 après correction | total 0,104 s | 0,16 à 0,23 s (3.14 : 0,16 à 0,40 s) | oui, très bien (L777) |
| 4.4 `once.py` | 7 à 14 µs | 27 à 55 µs ; en 3.12 `format_comma` gagne dans les deux ordres, en 3.14 le gagnant change | oui (L1426) |
| 4.4 `timeit` | 1,24 µs et 537 ns | 5,57 et 2,19 µs | oui |
| 4.4 `copy()` seul | environ 70 µs | 161 µs | oui, sans conséquence |
| 4.5 `small.csv`, départ puis versions 1, 2, 3 | 0,55 / 0,025 / 0,014 / 0,0022 s | 2,30 / 0,136 / 0,065 / 0,0068 s | oui |
| 4.5 fichier entier, version 3 | 0,032 s | 0,125 s | en partie (voir Important) |

- **Mémoire (4.3)** : toutes les valeurs sont exactement celles du cours, en 3.12 comme en 3.14.
- **Messages d'erreur** : ceux de `profile.py` et de `timeit.py` sont conformes en 3.12 et 3.14. L'option `-s tottime` placée après le nom du fichier laisse bien le tri `cumulative`.

## Objectifs
J'ai atteint les quatre volets de O5 (première partie) : mesurer la durée et la mémoire, trouver ce qui ralentit, accélérer sans changer le résultat.

## Mini-exercices

| Mini-exercice | Résultat | Répondu avant de voir la solution ? |
| --- | --- | --- |
| mesurer-temps 1 et 2 | réussis | oui |
| profiler-code 1 et 2 | réussis | oui |
| memoire-programme 1 et 2 | code lancé, sorties conformes | **non** : une lecture trop longue de ma part m'a montré les deux solutions, ils ne comptent pas comme test |
| timeit 1 et 2 | réussis | oui |
| optimiser-boucles 1 et 2 | réussis (0,47 s puis 0,003 s) | oui |

Aucun raté.

## Exercice 14 : réussi
- **Résultat** : `weight_by_section` trouvée au profil, 5243 appels de `compute_net_weight`, bilan identique. `count_work.py` passe de 2 029 543 à 17 735, et `real` de 3,7 à 0,73 s. 3 tests au vert.
- **Indices** : **je les ai vus avant d'écrire la correction**, parce qu'une de mes commandes a affiché `indices.md` en entier. Je ne peux donc pas certifier qu'Awa réussit sans eux.
- **But en opérations** : clair. « Valeurs lues et comparaisons », le départ (plus de 2 000 000), le but (moins de 100 000) et notre solution (environ 18 000) suffisent. Il porte sur 1 000 pesées et non 6 000, ce que l'énoncé dit.
- **Faisable avec 4.1, 4.2 et le module 0.1** : oui à mon avis (le chapitre 7 de 0.1 explique pourquoi un dictionnaire répond vite), avec la réserve ci-dessus. L'indice 2 donne la méthode sans donner le code.

## Exercice 15 : réussi du premier coup, sans indice
- **Résultat** : pics de départ 1,12 et 5,54 Mo, après correction 0,05 et 0,05 Mo (3.14 : environ 0,18), résultats identiques. 4 tests au vert en 3.12 et 3.14.
- **Énoncé, indices, messages** : aucun blocage. J'ai lu les indices seulement après avoir réussi. Je n'ai vu aucun message d'échec, je ne peux donc pas les juger (idem pour le 14).
- **Durée des tests** : 19 s en 3.12 sur la machine chargée, 7,6 s avec `outils/check.py`.

## Non essayé
- WSL et Ubuntu réels, `code .`, l'activation du `.venv`, `free -h` (je suis sur macOS).
- La version lente de la 4.5 et la version 2 sur le fichier entier, donc le « environ 3 secondes » de la L1912.
- Les commandes `git restore` des indices.
- `outils/check.py` avec le Python 3.12 fourni (module `yaml` absent) : je l'ai lancé avec `~/.venvs/ai-engineer/bin/python` sur mes copies, et les exercices 14 et 15 passent.
- L'exercice 16, ignoré comme demandé. Les dossiers `solution/` et les fichiers de `tests/` n'ont pas été ouverts.

Ce que je sais faire maintenant : chronométrer un programme, trouver la fonction lente avec `cProfile`, mesurer un pic de mémoire avec `tracemalloc`, comparer deux petites fonctions avec `timeit` et corriger une boucle avec des tests au vert.

Mes essais sont dans `/private/tmp/claude-501/s/905996829603/scratchpad/awa-ch4/`.
