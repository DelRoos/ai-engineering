# Relecture expert : leçon 4.2 `profiler-code` (0.3), 27 décembre 2026

Fichier relu : `fabrication/00-fondations/03-qualite/04-mesurer-les-performances/profiler-code/lecon.mdx`

**Verdict : 1 bloquant (format), 5 importants, 5 mineurs.** Les définitions, le code et les nombres d'appels sont justes. J'ai tout rejoué en 3.14.8 et 3.12.16. Aucun fichier du dépôt n'a été modifié.

**Longueur.** J'ai appliqué tous les remplacements et les deux coupes à une copie : +33 mots nets, soit environ 1 850. C'est juste au plafond. Pour garder une marge, saute M2 (environ 10 mots). La copie corrigée est ici : `/private/tmp/claude-501/s/905996829603/scratchpad/expert-4-2/lecon-essai.mdx`

## Bloquant

**B1. L492 : code en ligne de 40 caractères.**
- Texte : « Profile avant de corriger : `python -m cProfile -s tottime fichier.py`, avec les options avant le fichier. »
- Preuve : la limite est de 35 caractères (`regles-communes.md`, « Relevés et sources », règle 4 : « bloquant du test visuel »). `contenu.py` ne le détecte pas. C'est le seul dépassement ; le plus long ensuite est `{method 'append' of 'list' objects}`, à 35 tout juste.
- Remplacement :
```
- Profile avant de corriger, avec `-m cProfile -s tottime` écrit avant le nom du fichier.
```

## Important

**I1. L485 : la lectrice ne peut pas voir ce que la solution annonce.**
- Texte : « Dans le nouveau profil, `ncalls` vaut 1 pour `day_total`. »
- Preuve : la seule commande donnée (L460) finit par `| head -15`. Après la correction, `day_total` tombe à 0,000 ou 0,001 s et descend à la ligne 23 (3.14) ou 18 (3.12) de la sortie. Elle n'apparaît donc pas.
- Remplacement (`grep` et `|` sont vus au 0.2, chapitre 1 ; commande essayée dans les deux versions) :
````
Le programme affiche encore `0.068 %`. Dans le nouveau profil, `day_total` est trop bas pour `head -15`. Cherche sa ligne :

```bash
python -m cProfile shares.py | grep day_total
```

Son `ncalls` vaut maintenant 1.
````

**I2. L342 : aucun verdict si le but de 0,1 s n'est pas atteint (défaut 5).**
- Texte : « Il dépasse encore ? Refais le profil de l'exemple 2, avec ses deux commandes. `read_transfers` est maintenant en tête : c'est la prochaine étape à examiner. »
- Preuve : ce cas est probable sur un Core i3. Chez nous, PC chargé, j'ai obtenu 0,103 à 0,118 s en 3.14 et 0,104 à 0,106 s en 3.12. La lectrice est envoyée vers une étape que ni la 4.2 ni la 4.5 n'accélère (la 4.5 travaille sur `client_report.py`). Elle ne sait pas si elle a réussi.
- Ce qui reste vrai dans tous les cas : `Clients` passe de 90 % du total ou plus à environ 4 %, et `read_transfers` arrive en tête de nos fonctions (vérifié en 3.12 et 3.14).
- Remplacement, à partir de « Refais le profil » :
```
Ta correction est quand même réussie : `Clients` ne pèse presque plus rien. Refais le profil de l'exemple 2 : `read_transfers` est en tête. Ce serait la prochaine étape, mais cette leçon ne te demande pas de l'accélérer.
```

**I3. L203 : conclusion contredite par le tableau affiché (défaut 15).**
- Texte : « supposons la lecture du fichier dix fois plus rapide. Le bilan ne gagnerait que quelques centièmes de seconde. »
- Preuve : le seul tableau vu à ce stade donne `read_transfers` à 0,140 s de `cumtime`. Dix fois plus rapide, elle gagnerait 0,126 s, donc plus d'un dixième de seconde. Le rapport, lui, reste solide : environ 10 % de 1,208 s.
- Remplacement, vrai sur tout PC :
```
Le bilan resterait presque aussi long.
```

**I4. L201 : la règle de lecture échoue sur le programme de la leçon, une fois corrigé.**
- Texte : « Trie par `tottime`, et regarde la première ligne. »
- Preuve : après la correction, `-s tottime day_stats.py` en 3.12 donne `csv.py:112(__next__)` en première ligne (0,030 s), puis `read_transfers` (0,012 s). La première ligne est donc une fonction de Python, que L186 dit de « passer ». La règle ne marche que grâce au filtre de l'exemple 2.
- Remplacement :
```
2. **Quelle fonction travaille vraiment ?** Trie par `tottime`, et cherche la première ligne qui porte le nom d'un de tes fichiers.
```

**I5. L355 et L357 : une durée plus courte avec le profileur que sans.**
- Texte : « 1,091 s | 0,964 s » et « `count_clients` presque pas ».
- Preuve : c'est du bruit. Le profileur ne peut pas accélérer le code, et la leçon vient d'expliquer qu'il le ralentit. Trois mesures du relevé 3.14 : 1,091 → 1,386 ; 1,155 → 1,183 ; 1,117 → 0,964. Les miennes, PC un peu moins chargé : 0,583 → 0,717 et 0,883 → 0,960 en 3.14 ; 0,379 → 0,395 et 0,567 → 0,616 en 3.12.
- À faire au nouveau relevé : n'accepter que « Avec » supérieur ou égal à « Sans ». Le facteur 3 de `total_fees` est confirmé (3,2 en 3.14, 2,3 à 2,4 en 3.12).
- Remplacement de la phrase :
```
`total_fees` paraît environ trois fois plus lente qu'en vrai. `count_clients` change bien moins.
```

## Mineur

**M1. L348 : condition perdue (défaut 10).**
- Texte : « accumule ce retard ». La source dit « will **typically** accumulate this error ».
- Remplacement : `accumule en général ce retard[^python-profile].`

**M2. L207 et L227 : l'exemple promet d'éviter une relance « pour chaque tri », mais ne montre pas comment changer le tri.**
- À insérer après « sont affichées[^python-profile]. » :
```
Pour un autre tri, remplace `tottime` par `cumtime` dans le script.
```

**M3. L244 : le `.gitignore` n'existe pas dans le dossier de la leçon, qui n'est pas un dépôt.**
- Texte : « Ne le mets pas dans un commit. Ajoute plutôt `*.prof` à ton `.gitignore`. »
- Remplacement :
```
Dans un dépôt Git, ajoute `*.prof` au `.gitignore` : ce fichier n'a pas sa place dans un commit.
```

**M4. L150-151 : coupe non signalée.**
- La leçon dit que chaque ligne retirée est marquée `…`. Or les trois premières lignes du bilan manquent sans marque.
- Remplacement : ajouter une ligne `…` avant `Clients différents : 3667`.

**M5. Glossaire (défaut 17).**
- « profileur » et « goulot d'étranglement » sont absents de `docs/glossaire.md`. Les entrées proposées au journal sont correctes (catégorie B) : il reste à les ajouter.

**Coupes proposées**
- L142 : « `head` garde le début : le tableau entier dépasse cent lignes. » → « `head` garde le début du tableau. »
- L340 : supprimer « D'autres programmes occupaient notre PC pendant ces mesures. », **seulement** si le nouveau relevé est fait au calme.

**À relire après le nouveau relevé**
- L340 : « atteint de justesse avec 3.14, et manqué de peu avec 3.12 ».
- L'écart avec la 4.1 pour `count_clients` : 1,059 s ici, 0,444 s là-bas.

## Confirmé

- **Données et bilan** : les quatre lignes sont identiques en 3.12 et 3.14, avant et après la correction ; `1 passed` avant et après.
- **Nombres d'appels** :
  - Total : 134 563 appels en 3.14, 134 564 en 3.12.
  - Nos fonctions ont les mêmes `ncalls` à chaque passage.
  - `List reduced from 180 to 6` en 3.14, 177 en 3.12.
- **Comparaisons** : 15 834 489, donc « près de 16 millions » est juste.
- **Colonnes** : `ncalls`, `tottime`, `cumtime`, les deux `percall` et `3/1` sont conformes à la page lue. L'explication d'une fonction incluse dans une autre est juste : `main` à 0,000 ; le temps restant de `read_transfers` est presque tout dans `csv.py` ; `count_clients` travaille elle-même.
- **`not in`** : aucune ligne dans le tableau, son temps est bien dans le `tottime` de la fonction.
- **Options** : `-s`, `-o`, `strip_dirs`, `sort_stats` et `print_stats` se comportent comme décrit. `-s` placé après le fichier est ignoré sans message, dans les deux versions. `| head` n'a causé aucune erreur sur 12 lancements.
- **`profile.py`** : le message est exact en 3.12, et 3.14 ajoute bien le chemin.
- **Mini-exercices** : mêmes `ncalls` et même ordre pour nos fonctions en 3.14. En 3.12, `compute_fee` passe devant `build_receipts`, sans effet sur les réponses.
- **Sources** : j'ai relu dans les pages les passages sur les colonnes, la récursion, la compatibilité des fichiers, le retard accumulé, le benchmark, le goulot et les profileurs de lignes. J'ai retrouvé dans la FAQ les phrases sur les points chauds et la couverture. Aucune copie. Le bas de la page du MIT porte bien CC BY-NC-SA ; elle est seulement citée.
- **Suite des leçons** : le but, les personnages et la ligne `Total` en plus concordent avec la 4.1. La 4.5 renvoie correctement à la 4.2. Le renvoi au 0.1, chapitre 7, est exact (« vérifie les éléments un par un »).
- **Chapitres 6 et 7** : rien n'empiète sur leurs notions.
- **Format** : `contenu.py --lecon` donne 0 bloquant et 0 alerte. Aucune phrase de plus de 20 mots, ni dans la leçon ni dans mes remplacements.
- **Schéma** : juste et lisible. La part rayée de `read_transfers` (16 %) correspond au tableau. Le bas de l'image était coupé par mon outil ; j'ai lu la légende dans le code du SVG.

## Non vérifié

- Les durées au calme, et tout relevé sur un vrai Core i3 ou sous Ubuntu 24.04. La présence de `cProfile` et `pstats` dans le Python d'Ubuntu n'a pas pu être confirmée par une recherche web.
- L'affichage dans la plateforme (`visuel.py` non lancé), dont la largeur des tableaux sur téléphone.
- La licence CC BY 4.0 de Scientific Python Lectures : elle vient du journal, je n'ai pas rouvert `LICENSE.md`.
- Phrase sans preuve dans la page citée : « il faut les installer » (L250). Aucun extrait de `sources.yaml` ne la porte.
