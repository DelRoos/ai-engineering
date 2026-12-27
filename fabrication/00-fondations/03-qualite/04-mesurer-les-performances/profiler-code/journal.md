# Journal de fabrication — `0.3/profiler-code`

## Recherche — 27 décembre 2026

### Décisions
- Quatre pages citées, toutes lues avec `lire_page.py` : Python 3.14, « The Python Profilers » et « Programming FAQ » (section « Performance ») ; Scientific Python Lectures, « Optimizing code » ; MIT, The Missing Semester, « Debugging and Profiling » (2020).
- Licences : PSF v2 pour Python ; CC BY 4.0 pour Scientific Python Lectures (`LICENSE.md` du dépôt lu ce jour) ; CC BY-NC-SA pour le MIT (bas de la page), citée et résumée seulement.
- Une recherche en anglais, une en français : la seconde ne donne que la doc de Python.

### Écarté
- Real Python, Packt, freeCodeCamp, Towards Data Science : vus dans les résultats, non lus.

### Doutes
- aucun.

## Extraction — 27 décembre 2026

### Décisions
- 26 faits, chacun avec sa citation exacte.

### Écarté
- `profile` en Python pur, calibration, `runcall`, `Profile` dans un `with` : trop pour une première leçon.

### Doutes
- La doc dit que l'horloge avance « typiquement » par pas de 0,001 s : fait ancien, non repris.

## Plan — 27 décembre 2026

### Décisions
- La leçon 4.1 a déjà désigné `count_clients`. Le besoin n'est donc pas « qui est coupable ? », mais « comment le savoir sans chronomètre à la main, dans un programme de trente fonctions ? ».
- `read_transfers` sert à montrer un `cumtime` plus grand que le `tottime` ; `main` montre le cas extrême.
- Mini-exercice 1 : beaucoup d'appels normaux, chacun court. Mini-exercice 2 : beaucoup d'appels de trop. Les deux lectures de `ncalls` sont ainsi couvertes.

### Écarté
- `python -m pstats` interactif : un script de quatre lignes suffit et peut être relancé.
- flamegraph, perf, py-spy : non cités. line_profiler : une phrase, sans le nommer.

### Doutes
- Le mini-exercice 2 sort un calcul de la boucle, un réflexe de la leçon 4.5. Ici, on le **trouve** avec `ncalls` ; la 4.5 l'enseigne.

## Rédaction — 27 décembre 2026

### Décisions
- But de la correction, fixé par `regles-communes.md` : un bilan après chaque transfert, les quatre étapes en moins de 0,1 s au total. La vérification se fait avec la somme des étapes (`perf_counter`, `time_steps.py` de la 4.1 avec une ligne `Total` en plus), pas avec `real`.
- Relevés : macOS, Python 3.14.8 (`audits/releves/`), rejoués avec Python 3.12.16 (`audits/releves-3.12/`), `COLUMNS=80 NO_COLOR=1 PYTHONDONTWRITEBYTECODE=1`. `day_stats.py` est la version de `regles-communes.md`, recopiée sans changement.
- **Un seul script refait tout** : `audits/scripts/releves.py` (voir « Corrections » pour son emploi). Il tire les fichiers de `lecon.mdx` et joue les gestes dans l'ordre, dans un dossier temporaire.
- Les tableaux de `cProfile` sont des extraits de 80 colonnes au plus ; `…` marque chaque coupe. Sur plusieurs passages, la leçon montre celui dont la durée totale est la plus petite.
- « Sans, avec » le profileur : `audits/scripts/cmp.py` ; un seul passage par fonction, où la durée « avec » n'est pas plus petite que la durée « sans ».
- « Près de 16 millions de comparaisons » : `audits/scripts/count_cmp.py` donne 15 834 489.
- Le programme du mini-exercice 1 est `audits/scripts/receipts.py`. Ses numéros de téléphone sont fabriqués par une boucle ; aucun n'est montré.

### Écarté
- La ligne `builtins.exec` de l'exemple 1 est retirée de l'extrait, mais `3/1` est expliqué : Awa la verra à l'écran.
- La commande `time` : `real` compte aussi le démarrage de Python, donc ne répond pas au but.

### Doutes
- Rien n'a été relevé sous Ubuntu.
- Le PC des relevés était chargé et son processeur ralenti par la chaleur. Une heure d'attente n'a pas suffi (charge de 5 à 170, vitesse du processeur de 23 à 45 %). Les durées montrées sont donc environ trois fois plus longues que mes premiers essais au calme (`count_clients` : 0,37 à 0,42 s en 3.14, 0,28 à 0,29 s en 3.12), et l'écart avec celles de la 4.1 vient de là. Le coupable, les rapports et les nombres d'appels sont les mêmes. À refaire au calme avec `releves.py --ecrire`.

### Différences entre 3.12 et 3.14
- Même tableau, mêmes fonctions en tête, mêmes `ncalls` pour nos fonctions. Changent : le total des appels (134 564 contre 134 563), les numéros de ligne dans `csv.py` et `re/__init__.py`, le nombre de lignes du tableau (177 contre 180), l'ordre de lignes très proches.
- Fichier nommé `profile.py` : 3.14 ajoute « (consider renaming … ) » avec le chemin du fichier ; 3.12 s'arrête à `'run'`. La leçon le dit.
- Dans `total_fees`, le profileur multiplie la durée par 3 environ en 3.14, par 2,5 environ en 3.12.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Il compte combien de fois chaque partie a tourné… » | f1 |
| « Son cahier contient les appels de fonctions et leurs retours » | f3 |
| « `-s cumtime` choisit l'ordre du tableau » | f10 ; relevé 01 |
| Tableau des colonnes | f4, f5, f6, f7, f8 |
| « Une fonction qui s'appelle elle-même porte deux nombres » | f9 |
| « Les nombres d'appels de nos fonctions ne bougent pas » | relevés 01 (trois passages, 3.12 et 3.14) |
| « `main`… son `tottime` vaut 0.000 » | relevé 01 |
| « La fonction qui prend l'essentiel du temps est le goulot… » | f24 |
| « élargir le fond ne change rien… presque aussi long » | f25 ; déduction, relevé 01 |
| « `-o` écrit le profil dans un fichier… » | f11, f12 ; relevé 02 |
| « `strip_dirs`… `print_stats`… » | f13, f14, f15 ; relevé 02 |
| « la compatibilité n'est pas garantie ailleurs » | f16 |
| « Ne le mets pas dans un commit » | règle de la formation |
| « Il existe des outils qui mesurent chaque ligne » | f26 |
| « Python compare alors les éléments un par un » | module 0.1, chapitre 7 |
| « 3 667 comparaisons… près de 16 millions » | sortie du bilan ; `count_cmp.py` |
| « `not in` n'est pas un appel de fonction » | relevé 01 : aucune ligne pour la recherche ; f3 |
| « La documentation conseille de bien couvrir le code… » | f22, f23 |
| « `1 passed` avant et après » | relevés 04 et 06 |
| « les quatre lignes sont les mêmes » | relevé 07 |
| Tableau des étapes ; « `Clients` ne pèse presque plus rien » | relevés 05 et 08 (3.14 et 3.12) ; but : règles communes |
| « `read_transfers` est maintenant en tête » | relevé 09 |
| « Une fonction appelée très souvent… accumule ce retard » | f19, f18 |
| Tableau sans, avec | relevé 03 |
| « il n'est pas fait pour comparer des vitesses » | f17 |
| « ce qui suit le nom du fichier est donné à ton programme » | f10 ; relevé 10 |
| « `module 'profile' has no attribute 'run'` » | relevé 14 |
| Mini-exercice 1 | relevé 11 |
| Mini-exercice 2 ; « un nombre d'appels surprenant… » | relevés 12 et 13 ; f20 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| profileur (le) | B | *profiler* ; verbe : profiler | Outil qui compte les appels de chaque fonction d'un programme et le temps passé dedans, pour trouver ce qui ralentit | « pro-faï-leur » | 0.3 |
| goulot d'étranglement (le) | B | *bottleneck* | Partie d'un programme qui prend l'essentiel du temps : accélérer le reste ne change presque rien | « botol-nèk » | 0.3 |

## Corrections — 27 décembre 2026 (relecture expert)

- B1, I1 à I5, M1, M3, M4 et la coupe de la ligne 142 : appliqués. M2 : non fait, faute de place (décision de l'intégrateur). M5 : l'intégrateur s'en charge.
- « il faut les installer » : retiré, aucune source ne le disait.
- I2 : la leçon ne dit plus si **notre** PC atteint 0,1 s. Elle dit ce qui est vrai dans tous les cas (`Clients` ne pèse presque plus rien), puis quoi faire si le total de la lectrice est sous 0,1 s, ou au-dessus. La phrase sur notre PC occupé est retirée : aucune phrase ne dépend plus de la charge du relevé.
- I5 : le tableau montre maintenant un seul passage de `cmp.py`, 1,091 s puis 1,386 s, déjà gardé dans `audits/releves/03-sans-et-avec-profileur.txt`. L'ancienne valeur prenait le minimum de chaque colonne dans deux passages différents.
- Aucune nouvelle durée n'a été relevée pour la leçon.
- `releves.py` modifié. Il note la charge et la vitesse du processeur au début, au milieu et à la fin. Avec `--ecrire`, il refuse si la charge dépasse 4 ou si la vitesse est sous 80 %, et n'écrit alors rien, ni dans la leçon ni dans `audits/`. Il refuse aussi si un test n'est pas vert, si aucune mesure 3.14 « avec le profileur » n'est au moins égale à « sans », ou si une phrase de la leçon devient fausse (fonction en tête, « environ trois fois », « bien moins », `Clients` à plus de 10 % du total). Sans `--ecrire`, il ne modifie rien.
- Essais du script, sur une copie du dossier hors du dépôt : refus au départ (PC ralenti) sans rien écrire ; refus à la fin sur des mesures incohérentes ; écriture complète, avec les seuils levés pour l'essai. Dans ce dernier cas, seuls les extraits et les durées de la leçon changent.

## Relevés au calme — 27 décembre 2026

- `releves.py --ecrire`, sans aucun autre travail en cours : charge 2,8 à 3,6, vitesse du processeur 91 à 100 %. Toutes les durées de la leçon viennent de ce relevé (3.14 : 0,368 s puis 0,031 s ; 3.12 : 0,282 s puis 0,030 s).
- Un premier passage avait été refusé (vitesse 76 % à la fin). Le seuil n'a pas bougé : le script laisse maintenant refroidir le processeur entre deux séries.
- `Clients` pèse 92 % du total, comme en leçon 4.1.
