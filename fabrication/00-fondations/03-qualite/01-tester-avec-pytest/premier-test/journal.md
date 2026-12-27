# Journal de fabrication — `0.3/premier-test`

## Recherche — 27 décembre 2026

### Décisions
- Sources : la documentation de pytest 9.0.x (version installée par la formation), jamais `/en/stable/`. Sept pages, licence MIT.
- Page ajoutée à celles des règles communes : `reference/customize.html` (lue ce jour), pour `rootdir` et `.pytest_cache`.
- Titres : seul le vrai titre est cité, car celui gardé par l'outil est pollué par le menu.

### Écarté
- Les pages d'autres versions (6.2, 7.x, 8.x, stable) et les réponses de forum sur `collected 0 items` : ce cas est relevé en vrai.
- `pytest.approx` : autre réponse aux flottants, mais les frais sont des entiers ; la correction en entiers suffit.

### Doutes
- Aucune page en français de la documentation de pytest n'a été trouvée.

## Extraction — 27 décembre 2026

### Décisions
- 15 faits, citations recopiées des fichiers de `fabrication/pages/`.

### Écarté
- Les codes de sortie (leçon 3).

### Doutes
- aucun.

## Plan — 27 décembre 2026

### Décisions
- Ordre des gestes : un test qui réussit (20 000) pour lire l'en-tête, puis le test qui échoue (21 000), puis la correction et le vert.
- Trois exemples dans un seul dossier, car la leçon est une suite de gestes.
- Seconde erreur : changer la valeur attendue pour obtenir le vert. C'est le contresens le plus grave pour l'objectif.

### Écarté
- Options, codes de sortie et `pytest` seul (leçon 3) ; choix des cas (leçon 4) ; limites et `ValueError` (leçons 3 à 5).

### Doutes
- aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8, pytest 9.0.3, pluggy 1.7.0, `COLUMNS=80`, `NO_COLOR=1`. Sorties brutes dans `audits/releves/`.
- Remplacé dans la leçon : `platform darwin` par `platform linux`, et le chemin du dossier temporaire par `/home/awa/frais-premier-test`. Rien n'a été relevé sous Ubuntu.
- Les espaces en fin des lignes vides du rapport ont été retirés. Le reste des extraits est identique au relevé.
- Tous les blocs titrés de la leçon ont été rejoués dans l'ordre, dans un dossier neuf : 1 réussi ; 1 échec et 1 réussi ; 2 réussis ; 1 échec et 2 réussis ; 3 réussis.
- La correction est expliquée par le calcul : `21_000 * 1.1 / 100` (bloc exécuté), puis 231 000, 231 999, 231.
- « Résultat obtenu à gauche, attendu à droite » est présenté comme une règle de la formation : pytest ne l'impose pas.
- La documentation compte quatre étapes, avec *cleanup* ; la leçon le dit et garde trois temps.
- Contrôles ouverts : `outils/contenu.py` et `outils/production/sources.py`, pour savoir comment les mots et les citations sont comptés. Rien n'a été adapté au détecteur.

### Écarté
- Une boucle sur tous les montants : elle empiète sur les leçons 1, 4 et 8.
- Le schéma arrange-act-assert : les commentaires du code le montrent déjà.

### Doutes
- Piège rencontré au relevé, absent de la leçon : `receipt.py` modifié par script (`-` devenu `+`) dans la même seconde que sa création, donc même taille et même heure. pytest a rejoué l'ancien code et le test est resté rouge. Avec une seconde d'écart, il passe au vert. Cause probable, déduite : Python a réutilisé le `.pyc`. Une personne qui édite à la main ne va pas aussi vite. À savoir pour les tests automatiques des exercices.
- Les couleurs du terminal ne sont pas décrites : les relevés sont faits sans couleur.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Il utilise l'instruction `assert` ordinaire… » | f1 |
| « le fichier s'appelle `test_*.py` ou `*_test.py`… » | f4 |
| « la fonction a un nom qui commence par `test` » | f6 |
| « on écrit toujours `test_fees.py`… » | règle de la formation |
| « pytest ignore la fonction mal nommée sans te prévenir » | relevé `4-fonction-mal-nommee.txt` |
| « pytest est déjà installé dans le `.venv`… » | règle de la formation |
| « `pluggy` est un package installé en même temps que pytest » | relevé : dépendance `pluggy<2,>=1.5` dans les métadonnées de pytest 9.0.3 |
| « `rootdir` est le dossier de référence… » | f7 |
| « chaque test du fichier est montré par un caractère… » | f9 |
| « `[100%]` indique la part des tests déjà exécutés » | f10 |
| « Cette forme ajoute aussi le dossier courant… » | f5 |
| « Arrange… Act… Assert… » | f12, f13, f14 |
| « La documentation de pytest ajoute une quatrième étape… » | f11, f15 |
| « Lancé sans pytest, un `assert` faux montre la ligne… » | relevé `2c-python-seul.txt` ; module 0.1 |
| « Avant de lancer ton fichier de tests, pytest prépare une copie… » | f2, f3 |
| « pytest ajoute même une ligne… » (`where`) | relevé `2b-appel-direct.txt` |
| « `1.1` n'est pas gardé exactement » | module 0.1, `flottants` ; bloc exécuté |
| « Avec un fichier nommé `fees_check.py`… » | relevé `5-fichier-mal-nomme.txt` |
| « Dans `.pytest_cache`, pytest garde… » | f8 |
| « Dans `__pycache__`, il range la copie réécrite… » | f16 ; relevé `10-dossiers.txt` |
| « deux tests du même fichier portent le même nom… » | relevé `9-doublon.txt` |
| « `Command 'python' not found`… » | relevé du module 0.0, chapitre 3 |
| « il trouve seul les tests… il fait le bilan… il montre la ligne… » | f4, f2 ; relevé `2-rouge.txt` |
| « pytest en trouve deux… » | relevé `8-noms.txt` |

## Corrections (relecture 1) — 27 décembre 2026

### Décisions
- Version relue gardée dans `brouillons/v1.mdx`.
- 3 majeurs appliqués : les deux messages d'un `.venv` non activé ; ce qu'un `assert` faux montre sans pytest ; Salif à la place de « une cliente » (texte, code, sortie, plan).
- 10 mineurs : 9 appliqués ici. Le glossaire commun reste à l'intégrateur ; la définition de `assert` dans le vocabulaire de la leçon est alignée.
- Écart sur un mineur : pour le calcul qui ne tombe pas juste, 15 300 (168 300, puis 169) remplace 4 546. Ce montant est déjà calculé à la main dans la leçon 1.
- Raccord à la leçon 1 : l'ouverture part du script `check_fees.py` et dit ce que pytest ajoute (tests trouvés, bilan, valeurs).
- Ajouts communs : fichiers créés dans le dossier ouvert par `code .`, nom changé dans `mkdir` et dans `cd`.
- Schéma : cases claires opaques, textes foncés, légende recentrée et réécrite.
- Relevés refaits : `2-rouge.txt` (commentaire avec Salif) et `2c-python-seul.txt` ; nouveaux : `9-doublon.txt`, `10-dossiers.txt`. Les gestes ont été rejoués en entier dans un dossier neuf.

### Refusé
- Rien.

### Doutes
- Le message `Command 'python' not found` n'a pas été relevé ici : il vient du module 0.0.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| arrange-act-assert (l', m.) | A | AAA ; préparer, agir, vérifier | Façon d'écrire un test en trois temps : préparer les données, faire l'action, comparer le résultat | « a-rèïndj akt a-seurt » | 0.3 |
| rapport de test (le) | B | *test report* | Texte affiché après un lancement : tests trouvés, réussis, échoués, et détail de chaque échec | — | 0.3 |
