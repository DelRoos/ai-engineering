# Relecture expert : leçon 2.3 `capsys` (27 décembre 2026)

**Verdict : aucun bloquant, 3 corrections importantes, 8 mineures.** Toutes les sorties montrées sont exactes. Je n'ai modifié aucun fichier du dépôt.

Les numéros de ligne renvoient à `fabrication/00-fondations/03-qualite/02-des-tests-utiles/capsys/lecon.mdx`.

## Bloquant

Aucun.

## Important

**1. lecon.mdx:93 (et le titre l. 91) : le mécanisme est faux sur un point, et la leçon se contredit ensuite.**
- Défaut : « Le texte est déjà mis de côté. Il suffit de le donner au test » laisse croire que `capsys` donne accès à la capture générale de pytest. En réalité, `capsys` ouvre une capture à part, qui passe avant la capture générale.
- Conséquence : Awa ne peut pas comprendre la l. 274 (`-s` arrête la capture, mais pas celle de `capsys`), ni la l. 276 (`capsys` ne voit pas un autre programme, alors que pytest le capture par défaut).
- Preuve par la page lue (`d808c0660953e8c9`) : « When a capture fixture such as capsys or capfd is used, it takes precedence over the global capturing configuration ».
- Preuve par l'essai : une fonction qui lance `echo x` avec `subprocess` donne `capsys.readouterr().out == ''`. Le rapport affiche pourtant `x` sous `Captured stdout call`. Il y a donc bien deux captures.
- Texte proposé, l. 93 : « pytest sait donc mettre un texte de côté. Il reste à le donner au test. C'est le rôle de **`capsys`**, une fixture fournie par pytest. Elle ouvre une capture réservée à ce test, que le test peut lire[^pytest-capture]. » La suite ne change pas.
- Texte proposé, l. 274 : « Un test qui demande `capsys` a sa propre capture. Elle reste active, même avec `-s`[^pytest-capture]. »
- À corriger aussi dans `plan.yaml` : « permet au test de lire cette capture ».

**2. lecon.mdx:323 (et 304) : la « Correction » reprend ce que la leçon déconseille à la l. 177.**
- Défaut : la l. 177 dit que `"220" in captured.out` accepte aussi `Frais : 2200 FCFA`, et d'écrire `"Frais : 220 FCFA"`. Le code présenté comme corrigé utilise pourtant `"220"`.
- Preuve : essai avec `Frais : 2200 FCFA` ; `"220" in out` est vrai, `"Frais : 220 FCFA" in out` est faux.
- Texte proposé, l. 322-323 :
  ```python
  assert "Montant : 20000 FCFA" in captured.out
  assert "Frais : 220 FCFA" in captured.out
  ```
- Aligner aussi le code fautif, l. 303-304. Il faut alors relever de nouveau la l. 308 et changer le titre l. 295. Le titre peut devenir « Le texte a disparu à la seconde lecture ».

**3. `docs/glossaire.md` : `capsys` est absent (défaut 17).**
- L'entrée proposée au journal convient : catégorie A, définition juste. Il faut l'intégrer avant l'assemblage.
- Les autres mots en gras signalés par le tableau (affiche, capture, Appeler, Lire…) sont de l'insistance, pas des termes à ajouter.

## Mineur

**4. lecon.mdx:181 : « Lire vide la capture » n'est prouvé qu'à moitié.**
- Le renvoi `pytest-capture` dit « snapshots the output so far », sans parler de vider.
- La page `reference.html` déjà lue (`e95c7350c7fe37b6`) le dit : « Read and return the captured output so far, resetting the internal buffer. »
- Ajouter ce fait (f13) à `sources.yaml`, puis écrire : « La lecture vide la capture : la suivante ne contient que le texte affiché depuis[^pytest-reference]. »

**5. lecon.mdx:313-315 : il manque la variante la plus probable du piège, lire `.out` puis `.err` en deux appels.**
- Une seule lecture emporte les **deux** flux.
- Preuve : après `show_fee(499)`, `readouterr().out == ""` passe, puis `"Refusé" in readouterr().err` échoue avec `assert 'Refusé' in ''`.
- Ajouter après la cause : « Une lecture emporte les deux flux. Lire `.out`, puis `.err` dans un second appel, donne donc aussi un texte vide. »

**6. lecon.mdx:276 : `capfd` arrive sans être présenté.**
- Texte proposé : « Si ton code lance un autre programme, son texte lui échappe : demande plutôt `capfd`, une autre fixture de pytest, qui s'emploie de la même façon[^pytest-capture]. »
- Le journal dit « non essayé ». Je l'ai essayé : `capfd` lit bien `x\n`, et `capsys` lit `''`.

**7. lecon.mdx:389 : la consigne est moins précise que la solution (défaut 18).**
- La solution vérifie `captured.err == ""` dans le premier test, mais la consigne ne demande les deux flux que pour le second.
- Texte proposé : « Le premier vérifie tout le bilan pour 20 000, 7 000 et 1 000 FCFA. […] Le second vérifie une journée sans transfert. Contrôle les deux flux dans chaque test. »

**8. lecon.mdx:174 : « améliore une simple formule » est ambigu.**
- Dans une leçon sur un calcul de frais, « formule » se lit comme le calcul.
- Texte proposé : « quand quelqu'un change seulement un mot du message ».

**9. lecon.mdx:181 : « le rapport de l'exemple 1 n'a pas de partie `Captured stdout call` ».**
- C'est exact, je l'ai vérifié. Mais l'extrait des l. 127-133 s'arrête avant la fin du rapport, donc il ne le montre pas (défaut 30).
- Texte proposé : « C'est aussi pourquoi, sur ton écran, le rapport rouge de l'exemple 1 n'avait pas de partie… »

**10. lecon.mdx:89 : trois « il » désignent tour à tour pytest et le test.**
- Texte proposé : « Si le test échoue, pytest joint en général ce texte au rapport[^pytest-capture]. Si le test réussit, tu ne vois rien. »

**11. lecon.mdx:87 : « Le `assert` ».**
- Écrire « L'`assert` ne l'a jamais reçu », la forme la plus employée au chapitre 1.

## Vérifié et conforme

- **Exécution** avec Python 3.14.8 et pytest 9.0.3. J'ai extrait les blocs du MDX et les ai rejoués dans l'ordre, dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/exp-capsys/`. Les blocs « à lire » et les deux erreurs ont tourné aussi. Tout correspond à la leçon :
  - `None` ; `1 passed`, puis le rouge avec `{amount}` ; `2 passed`, puis le rouge sans `file=sys.stderr` ;
  - `4 passed`, et `essai` affiché avec `-s` ;
  - `\n` manquant et double lecture ;
  - mini-exercice 1 : A rouge, B rouge, C vert, D rouge ; mini-exercice 2 : `2 passed`.
- **Mini-exercice 2** : la solution attrape bien un message envoyé sur le mauvais flux. Je l'ai cassée pour le vérifier.
- **Citations** : f1 à f12 sont toutes présentes dans `fabrication/pages/`. À part les points 1 et 4, les phrases respectent leurs conditions (« en général » est gardé).
- **`fees.py`** : identique à celui de la leçon 1.3. Les flux `stdout` et `stderr` ont bien été vus en 0.1 (chapitre 18) et en 0.2.
- **Schéma** : juste, lisible à 360 px, étapes 1 à 3 accordées au texte, texte alternatif complet.
- **Longueur** : environ 1 635 mots selon mon compte.
- **MDX** : `contenu.py --executer` ne signale que l'absence de front matter et de sections, normale avant l'assemblage. Son alerte « 2 `<Erreur>`, 3 attendues » vise un cours entier.
- **Périmètre** : aucun empiètement (`input`, dates, logging absents ; `capfd` en une phrase).
- **Sécurité et licences** : pas de commande dangereuse, pas de secret, pas de chemin réel. Je n'ai vu aucune recopie longue, mais je n'ai pas lancé de contrôle automatique de copie.

## Non vérifié

- Le comportement sous Ubuntu/WSL : tout a tourné sous macOS.
- Le rendu réel dans la plateforme : j'ai seulement converti le SVG en image.
- L'origine du nom `capsys` et sa prononciation. La leçon présente l'origine comme un moyen de retenir le nom, ce qui est correct.
- Les pages en ligne : j'ai contrôlé les copies de `fabrication/pages/`, pas les sites.
- La cohérence de fond avec les autres leçons du chapitre 2 : j'ai seulement cherché les mentions de `capsys`, `show_fee` et `print`, sans rien trouver.
