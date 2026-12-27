## Relecture élève (étape 7), module 0.3 chapitre 2 « Des tests utiles »

Fichier relu : `00-fondations/03-qualite/cours/02-des-tests-utiles.mdx`. Mes fichiers d'essai sont dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/awa/`. Je n'ai rien modifié dans le dépôt, et je n'ai ouvert ni `solution/`, ni `fabrication/`, ni les exercices.

### Bloquants
Aucun.

### Gênants

1. **Ligne 2343, leçon 2.6, exemple 2.**
   - Ce que j'ai lu : le cours montre d'abord l'échec de `list_cities`, puis celui de `split_name`. Il dit ensuite « Copie la réponse de Python pour le premier, et trie les villes pour le second ».
   - Problème : pour moi, « le premier » est `list_cities`. C'est l'inverse de ce qu'il faut faire (le premier est celui du fichier).
   - Proposition : « Corrige les deux exemples. Pour `split_name`, copie la réponse de Python. Pour `list_cities`, trie les villes. »

2. **Ligne 251, leçon 2.1, exemple 2.**
   - « Ajoute maintenant le transfert de Salif » : le texte ne dit pas dans quel fichier. Le nom n'est que dans un commentaire MDX, invisible à l'écran, et le bloc n'a pas de titre. J'ai deviné `test_old_fees.py`.
   - Proposition : « Ajoute à la fin de `test_old_fees.py` le test du transfert de Salif : »

3. **Ligne 325, leçon 2.1, branches.**
   - « Ajoute un test avec `assert apply_discount(220, False) == 220` » : ni fichier, ni nom de fonction. Je dois inventer la fonction entière.
   - Proposition : donner le bloc complet, `def test_client_pays_full_fee():` avec son `assert`, « à la fin de `test_discount.py` ».

### Mineurs

4. **Ligne 358, 2.1.** « Ouvre `index.html` dans ce dossier » : après `explorer.exe .`, « ce dossier » n'est pas clair. Proposition : « ouvre le dossier `htmlcov`, puis double-clique sur `index.html` ».
5. **Ligne 340, 2.1.** La sortie réelle contient aussi, au milieu, `ERROR: Coverage failure: total of 83 is less than fail-under=90`. Ce `ERROR` n'est pas annoncé. Proposition : ajouter cette ligne à l'extrait.
6. **Ligne 273, 2.1.** « Un script que le test lance à part, comme un autre programme, n'est pas mesuré ici » : je ne vois pas de quoi on parle, rien ne l'a montré. Proposition : supprimer la phrase.
7. **Ligne 795, 2.2.** « Imagine que la cliente s'appelle Aïcha, et que le test l'écrive en `cp1252` » : hypothèse abstraite, sur un autre fichier que celui du test. Je l'ai relue trois fois. Proposition : « Sans `match`, n'importe quelle `ValueError` suffirait, même une erreur d'encodage (`UnicodeDecodeError`). Le test serait vert sans avoir lu le montant. »
8. **Lignes 3491 et 3509, résumé et vocabulaire.** « En dur », « chaîne littérale » et `__doc__` ne sont pas expliqués dans ce chapitre. Proposition : « au lieu de l'écrire dans son code » ; et « Texte placé au début d'une fonction, d'une classe ou d'un module pour l'expliquer ». Je n'ai pas vérifié si les modules précédents les définissent.
9. **Répétition.** Le paragraphe « Prépare ton dossier » est identique dans les huit leçons, et `fees.py` est redonné en entier à chaque fois. C'est annoncé à la ligne 55 et rassurant, mais je finis par le sauter.

### Ce qui a été vérifié
- **Sorties :** toutes celles que j'ai pu rejouer concordent (couverture, `tmp_path`, `capsys`, `monkeypatch`, marqueurs, doctest, `pytest.toml`, TDD, messages des encadrés d'erreur). Les seuls écarts sont les durées, les chemins et le point 5.
- **Durée du test long (ligne 2894) :** 0,37 s au lieu de 0,18 s, et jusqu'à 2 s au premier passage sur une machine chargée. Le cours prévient que les durées changent.
- **Renvois :** ceux des erreurs fréquentes et le résumé sont justes. « Le même `fees.py` qu'en leçon 1.3 » est exact.
- **Mots et gestes :** les autres mots et gestes vérifiés (`$?`, `ls -a`, `explorer.exe`, `-k`, node id, `lambda`, `yield`, teardown) ont bien été appris avant.
- **Phrases :** pas de phrase gênante par sa longueur.
- **Arrêts :** je ne me serais arrêtée nulle part définitivement. Le chapitre est très long, et le conseil « une ou deux leçons par séance » est utile.

### Mini-exercices (16)
- **Essayés à l'aveugle, réussis (10) :** tester-fichiers-1 et 2, capsys-1 et 2, monkeypatch-2, marqueurs-2, doctest-1 et 2, organiser-tests-2, tdd-2.
  - Sur doctest-2, j'ai recopié `115.66666666666667` au lieu d'utiliser `round`. L'exemple passait, mais c'est moins bien.
- **Pas à l'aveugle (6) :** couverture-1 et 2, monkeypatch-1, marqueurs-1, organiser-tests-1, tdd-1. La solution s'est affichée dans la même page que la question avant que je note ma réponse. Leur code tourne comme annoncé, mais je ne peux pas garantir qu'ils sont faisables sans aide.

Aucun indice utilisé, les exercices de `exercices/` étant exclus.

### Non vérifié
- `pip install pytest-cov`, sa taille (290 Ko) et sa sortie.
- WSL et Ubuntu : essais faits sur Mac, donc `source`, `code .`, `explorer.exe .` et les chemins Linux restent à voir.
- L'affichage de la page `htmlcov` dans un navigateur, les schémas SVG, le rendu sur la plateforme et les liens des sources.
- Le comportement un autre jour que dimanche : nous sommes le 27 décembre 2026, un dimanche.

Je sais maintenant trouver le code non testé, tester des fichiers, un affichage et une date, marquer des tests, les ranger et avancer en TDD. **Oui, je peux aller au bout du cours seule.** Les trois points gênants me feraient perdre quelques minutes, sans me faire abandonner.
