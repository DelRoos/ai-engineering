# Journal de fabrication — `0.3/optimiser-boucles`

## Recherche — 27 décembre 2026

### Décisions
- Le dossier n'avait pas de `traces/contexte.md` : le périmètre vient de `../regles-communes.md` et de `fiche.md`.
- Trois recherches web, en français et en anglais, puis lecture avec `lire_page.py`. Cinq pages retenues : la FAQ de Python 3.14 (section sur la vitesse), l'article de Martin Fowler dans IEEE Software (2002), et trois pages du cours « Performance Profiling & Optimisation (Python) » des Carpentries (CC BY 4.0).
- L'article de Fowler est sous droits réservés : il est résumé, jamais traduit en entier.

### Écarté
- `wiki.python.org`, PerformanceTips : la page ne renvoie qu'une redirection, son texte n'a pas pu être lu. Elle n'est pas citée, et les deux fichiers vides ont été retirés de `fabrication/pages/`.
- Martin Fowler, « Is Optimization Refactoring » : page lue, non utilisée.
- La phrase de Knuth sur l'optimisation prématurée : lue seulement en citation dans le cours des Carpentries, pas dans le texte de 1974. Non citée, comme le demandent les règles communes.

### Doutes
- aucun.

## Extraction — 27 décembre 2026

### Décisions
- 11 faits. Les citations du PDF de Fowler gardent les coupures de mots du texte extrait.

### Écarté
- L'ordre d'insertion des dictionnaires : déjà enseigné au module 0.1, simple renvoi.

### Doutes
- aucun.

## Plan — 27 décembre 2026

### Décisions
- Le programme lent contient trois gaspillages, retirés un par un : la lecture du fichier à chaque tour, le grand total à chaque tour, les boucles imbriquées.
- La recherche dans une liste (`client not in clients`) est le cas de la leçon 4.2 : un renvoi, pas d'explication. Le cas nouveau est le dictionnaire des totaux ; le mini-exercice 2 montre le dictionnaire qui remplace une recherche.
- **500 lignes et non 10 000 pour la version lente** : elle prend environ 0,5 s sur notre PC au calme, 1 à 2 s chargé. Avec 1 000 lignes, elle dépassait 2 s. La leçon ne fait jamais lancer la version lente ni les étapes 1 et 2 sur le fichier entier.
- Le but chiffré est fixé avant la première modification. (Premier jet : une seconde. Corrigé après relecture : le but commun, moins de 0,1 s.)

### Écarté
- Notation O, `lru_cache`, NumPy : hors périmètre.
- Un exercice sur l'ensemble : leçon 4.2.

### Doutes
- `client_report.py` est aussi un nom de fichier de la leçon 2.7. Les dossiers sont différents et les règles communes imposent ce nom.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8 et 3.12.16, `COLUMNS=80 NO_COLOR=1 PYTHONDONTWRITEBYTECODE=1`. Un script tire les fichiers du texte de la leçon et refait les gestes dans l'ordre, dans un dossier neuf, avec les tests avant la première modification et après chacune (`audits/releves/rejeu-de-la-lecon.txt`).
- **PC chargé** : d'autres agents travaillaient en même temps, avec des écarts de 1 à 3. Les durées montrées viennent donc d'une série où les versions sont lancées en alternance, 20 fois chacune, dont on garde la plus petite (`audits/releves/durees.txt`). La leçon le dit.
- Le bilan complet des 10 000 transferts est identique entre l'étape 2 et l'étape 3 (empreinte comparée dans le rejeu).
- `Counter` avec `+=` est environ deux fois plus lent que le dictionnaire simple dans toutes les séries, en 3.12 et en 3.14. Le résultat surprend : la leçon le montre au lieu de recommander `Counter`. `Counter(liste)`, pour compter, était plus rapide que la boucle (environ 1,4 fois) ; ce n'est pas montré.
- `any` avec une expression génératrice s'arrête aussi, mais un essai l'a montré plus lent que `return` quand la réponse est absente. La leçon mesure la version avec `return` et cite `any`.
- Sortie de `cProfile` : l'extrait retire des lignes, sans rien changer aux lignes gardées.
- Schéma regardé en image à 360 px, sur fond blanc et sur `#111827`, avec `rsvg-convert`, pas dans la plateforme.
- Outils ouverts : la fonction `nb_mots` et la partie longueur de `contenu.py`, pour connaître le nombre de mots. Rien n'a été adapté au détecteur.

### Écarté
- Donner `day_stats.py` : la leçon 4.2 l'a déjà corrigé.
- Conseiller des noms plus courts, `append` rangé dans une variable et autres micro-astuces : hors périmètre.

### Doutes
- Rien n'a été relevé sous Ubuntu ni sur un Core i3. Les rapports entre versions peuvent y être différents.
- La version lente sur le fichier entier a été lancée deux fois, PC très chargé : 399 s et 601 s. Au calme, elle serait sans doute de deux minutes environ (3 668 lectures à 0,03 s) : c'est un calcul, pas une mesure. La leçon dit seulement « plusieurs minutes ».
- La version 2 sur le fichier entier : 3,10 s au mieux dans `durees.txt`. Un essai plus ancien, à 1,9 s, n'a pas été gardé dans les relevés : il ne compte pas.
- Les renvois aux leçons 4.1, 4.2 et 4.4 suivent les périmètres des règles communes : ces leçons s'écrivaient en même temps.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Avec les 10 000 transferts… plusieurs minutes » | relevé `durees.txt`, version de départ, fichier entier |
| « temps de la boucle ≈ nombre de tours × travail d'un tour » | déduction |
| « Tu as donc deux voies… » | f1 |
| « la documentation de Python recommande donc de bons tests » | f6 (et f5) |
| « une optimisation a souvent peu d'effet… » | f3 |
| « Sans cette mesure, tu sais seulement… » | f4, f2 |
| « 470 lectures du fichier » | relevé `cProfile`, même nombre en 3.12 et 3.14 |
| Durées des exemples 1 et 2 | relevé `durees.txt` |
| « 36 670 000 fois » | calcul : 3 667 × 10 000 |
| « un dictionnaire garde l'ordre d'insertion » | module 0.1, chapitre 7 |
| « Retrouver une clé… en général beaucoup plus rapide » | f9 |
| « Elle a des chances d'être plus rapide… sans garantie » | f7 |
| « Les fonctions intégrées comme `sum`… » | f10 |
| Durées de l'exemple 3 | relevé `durees.txt` |
| « au 43e transfert » | relevé : premier montant d'au moins 490 000 |
| « Une optimisation poussée rend souvent le code… » | f11 |
| « Une étape qui prend 1 % du temps… » | f12 |
| « Le premier test du bilan attrape cette faute » | rejeu, partie « total = 0 sorti » : `1 failed, 1 passed` |
| Durées du mini-exercice 2 | relevé `durees.txt` |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| optimiser | B | *to optimize*, optimisation (*optimization*) | Rendre un code plus rapide, ou moins gourmand en mémoire, sans changer son résultat | — | 0.3 |

## Corrections après relecture expert — 27 décembre 2026

Rapport : `audits/relecture-1-expert.md`. Version relue : `brouillons/v1.mdx`, inchangée. Les 15 points sont appliqués, aucun refusé.

- **1** : but commun aux leçons 4.1, 4.2 et 4.5, moins de 0,1 s pour 10 000 transferts. Ajout : « Le démarrage de Python ne compte pas », comme en 4.1, car le programme chronomètre `build_report` seul. La version finale tient : 0,0321 s (3.14) et 0,0338 s (3.12) dans `durees.txt`. PC ralenti par la chaleur (vitesse limitée à 23 %), elle a donné 0,12 s : le conseil pour un PC plus lent est gardé.
- **2** : « environ 3 secondes » (3,0990 s, `durees.txt`).
- **3** : la ligne affichée ne prouve rien pour les autres clients ; ce sont les tests qui vérifient.
- **4** : fonction donnée à `timeit.repeat` expliquée sur place, `assert` avant les mesures, commande donnée. Leçons 4.1, 4.2 et 4.4 lues : `make_data.py` identique, la plus petite durée et le code en texte y sont bien enseignés. Renvoi ajouté vers le total du jour (`day_total`), exercice 2 de la 4.2.
- **5** : les deux lenteurs retirées par la version 3 sont dites. Mesure de l'expert ; le script de relevés la refait.
- **6** : « version 1, 2, 3 » pour le code, « étape » pour l'ordre des gestes. Les fichiers `durees.txt` et `rejeu-de-la-lecon.txt` disent encore « étape » : même numéro.
- **7 à 15** : appliqués. En 12, la commande est dans un bloc, car elle dépasse 35 caractères. L'extrait de `cProfile` vient du plus rapide de 9 lancements.
- **Durées non refaites** : PC ralenti par la chaleur. Un script extrait les fichiers de la leçon et refait tous les relevés ; son essai (un tour) a tout lancé sans erreur, en 3.14 et en 3.12. Ses durées ne sont pas reprises dans la leçon.
