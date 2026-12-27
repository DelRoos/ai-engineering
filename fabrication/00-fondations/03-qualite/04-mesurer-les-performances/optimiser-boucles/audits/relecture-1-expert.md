# Relecture expert de la leçon 4.5 `optimiser-boucles` (27 décembre 2026)

Fichier : `fabrication/00-fondations/03-qualite/04-mesurer-les-performances/optimiser-boucles/lecon.mdx`

**Verdict : aucun bloquant, 5 importants, 10 mineurs.** Le code, les tests, les citations et les rapports de vitesse tiennent en 3.14 et en 3.12. Les défauts portent surtout sur le but, qui contredit la 4.1, et sur ce que la sortie prouve vraiment. Les remplacements ajoutent environ 200 mots nets (estimation), soit environ 1 780 : à mesurer après application.

## Bloquant

Aucun.

## Important

**1. Lignes 3, 21, 227 et 283 : le but contredit la leçon 4.1 et la règle commune.**
- Textes : « Chaque soir, le service de transfert de Yaoundé établit un bilan par client » (l. 3) ; « Ici : moins d'une seconde pour 10 000 transferts » (l. 21) ; « Le but est d'une seconde, donc on continue » (l. 227).
- Preuve : le tableau « Faut-il accélérer ? » de la 4.1 donne « Un bilan, une fois par soir | moins de 10 s | But atteint : ne change rien ». `regles-communes.md` fixe un but commun à 4.1, 4.2 et 4.5 : un bilan après chaque transfert, en moins de 0,1 s.
- Avec le but du soir, il faudrait s'arrêter dès l'étape 1 : `durees.txt` donne 7,14 s sur le fichier entier. L'étape 2 (3,10 s) serait inutile. Rien dans la leçon ne justifie « une seconde ».
- La version finale tient sous 0,1 s : 0,0321 s dans le relevé, et chez moi 0,059 à 0,065 s (3.14) et 0,041 à 0,042 s (3.12), PC un peu plus calme. Sur PC chargé, le rejeu du journal monte à 0,18 s ou plus : il faut donc un verdict pour l'apprenante au-dessus du but.
- Remplacement, ligne 3 :

> Au guichet de Yaoundé, Mireille veut un autre bilan après chaque transfert : le total envoyé par chaque client, et sa part dans le total du jour. Avec 500 transferts, le programme répond vite. Avec les 10 000 transferts de la journée, elle attend plusieurs minutes.

- Remplacement, ligne 21 :

> 1. **Fixer un but.** Ici, celui de la leçon 4.1 : moins de 0,1 s pour 10 000 transferts.

- Remplacement, ligne 283 (la ligne 227 est au constat 2) :

> Le but est atteint chez nous, et le code est plus court qu'au départ. **Mireille s'arrête là.** Chez toi, la durée dépasse 0,1 s ? Ferme les autres programmes et remesure. Elle dépasse encore ? Refais le profil : la lecture du fichier est sans doute devenue l'étape la plus longue.

(Vérifié en 3.14 : lecture seule 0,062 s sur 0,079 s au total.)

**2. Ligne 227 : « environ 2 secondes, dans le meilleur cas » n'est pas dans les relevés (défaut 11).**
- Preuve : `audits/releves/durees.txt`, étape 2, `transfers.csv` : minimum 3,0990 s en 3.14 et 3,9272 s en 3.12. Mes six lancements vont de 2,53 à 3,56 s. Le 1,9 s du journal n'a pas de trace.
- Remplacement du paragraphe :

> Le but est-il atteint ? Pas besoin de lancer le fichier entier : chez nous, il demande encore environ 3 secondes, dans le meilleur cas. Le but est de 0,1 seconde, donc on continue.

**3. Ligne 212 : la ligne affichée ne prouve pas que le résultat est inchangé (défauts 15 et 30).**
- Texte : « La première ligne n'a pas bougé. C'est environ vingt fois plus rapide : on garde. »
- Preuve : j'ai lancé la version fausse de l'erreur 1 (`total = 0` sorti de la boucle). Elle affiche **exactement la même ligne**, `469 clients, premier : ('C-1326', 124000, 0.1)`, en 3.14 et en 3.12. Seul le test échoue (`1 failed, 1 passed`). L'apprenante peut donc se fier à une ligne qui ne voit pas la faute que la leçon enseigne.
- Remplacement :

> C'est environ vingt fois plus rapide : on garde. La première ligne n'a pas bougé, mais elle ne montre qu'un seul client. Ce sont les tests qui vérifient les autres.

- À la fin du symptôme de l'erreur 1 (l. 388), remplacer « Les totaux grossissent de client en client. » par :

> Les totaux grossissent de client en client. Pourtant, la ligne affichée par le programme reste la même, car le premier client est juste.

**4. Lignes 294-356 : une fonction passée à `timeit.repeat`, sans explication, et aucune commande de lancement (défaut 12, règle commune).**
- Preuve : la 4.4 dit « le code à mesurer est un texte » et ajoute `globals=globals()`. Ici, `timeit.repeat(function, …)` et `lambda: sum(amounts)` arrivent sans un mot. La règle commune demande la phrase sur place. La leçon ne dit jamais non plus de lancer `python gains.py`.
- La 4.4 demande aussi de vérifier d'abord que les versions donnent le même résultat. `gains.py` ne le fait pas (défaut 34).
- Dans `gains.py`, juste avant `def show` (essayé en 3.14 et 3.12, `ruff` au vert, sortie inchangée) :

```python
for limit in [490_000, 500_000]:
    assert has_big_full(limit) == has_big_stop(limit)
assert sum_loop() == sum(amounts)
assert totals_dict() == totals_counter()
```

- Entre le bloc de code et la sortie :

> En leçon 4.4, tu donnais à `timeit.repeat` le code en texte. Tu peux aussi lui donner une fonction, sans parenthèses : il l'appelle lui-même à chaque tour. `lambda:` crée une petite fonction sans paramètre, utile quand l'appel contient une valeur. Les `assert` vérifient d'abord que les versions sont d'accord. Lance `python gains.py` :

**5. Lignes 237 et 254 : l'étape 3 change deux choses, et le gain est attribué à une seule.**
- Texte : « **Changer une chose.** » puis « La liste `clients` disparaît, et sa recherche lente avec elle ». Le titre et le tableau attribuent tout au « seul passage ».
- Preuve : j'ai mesuré une version intermédiaire, boucles imbriquées gardées mais `clients` en dictionnaire. Sur `small.csv`, 3.14 : 0,069 s (étape 2), 0,046 s (intermédiaire), 0,008 s (étape 3). En 3.12 : 0,052, 0,044 et 0,005 s. La recherche dans la liste compte donc pour une part du gain, mais les boucles imbriquées en font la plus grande part.
- Remplacement de la phrase ligne 254 :

> La liste `clients` disparaît, et sa recherche lente avec elle (leçon 4.2). Ce changement retire donc deux lenteurs à la fois, car le même dictionnaire remplace les deux. La plus grande part du gain vient des boucles imbriquées.

## Mineur

**6. Lignes 26, 185, 240 et 276-279 : « étape » désigne deux choses (défaut 16).** « Reviens à l'étape 4 » parle de l'ordre des gestes et du schéma ; « Étape 3 : un seul passage » parle d'une version du code. Remplacer dans les titres de blocs par `client_report.py (build_report, version 1)` et `(build_report, version 3)`, et dans le tableau par « Version 1 : une seule lecture », « Version 2 : un seul grand total », « Version 3 : un seul passage ».

**7. Lignes 174-178 : lignes retirées non signalées.** Le vrai tableau a deux lignes entre l'en-tête et `build_report` (`builtins.exec`, `<module>`). La 4.2 marque ces coupes par `…`. Mettre `…` seul sur une ligne après l'en-tête, et « Voici un extrait. Des lignes ont été retirées à l'endroit marqué `…`. »

**8. Ligne 180 : « Le profileur ralentit beaucoup le programme » s'appuie sur un rapport gonflé.** Le bloc suggère 6,4 fois (3,466 contre 0,5456 s), alors que le PC était chargé pendant le profil. À charge comparable, je trouve environ 2 fois en 3.14 (2,66 contre 1,37 s) et 2,5 fois en 3.12 (2,01 contre 0,81 s). Remplacement :

> Le profileur ralentit le programme, et notre PC était plus chargé à ce moment : ne compare pas ces durées à la précédente.

**9. Ligne 5 : « Moussa a déjà trouvé le coupable avec `cProfile` : une boucle ».** La 4.2 dit : « Le profil donne une fonction, pas une ligne ». Remplacement :

> Moussa a déjà trouvé le coupable avec `cProfile` (leçon 4.2) : la fonction `build_report`, dans `client_report.py`. Elle est faite de boucles.

**10. Ligne 288 : `Counter` n'est pas une fonction.** Le glossaire dit « sous-classe de dictionnaire ». Remplacer « Employer une fonction fournie, comme `sum` ou `Counter`. Elle a des chances d'être plus rapide » par « Employer un outil fourni par Python, comme `sum` ou `Counter`. Il a des chances d'être plus rapide ».

**11. Ligne 371 : conclusion incomplète sur `Counter`.** Le module 0.1 l'enseigne surtout sous la forme `Counter(liste)`, qui est plus rapide que la boucle : 2,50 contre 3,80 ms en 3.14, 2,55 contre 4,55 ms en 3.12. Le journal le sait, la leçon non. L'ajout de montants un par un, lui, reste bien deux fois plus lent. Remplacement :

> - **`Counter`** est ici environ deux fois plus **lent** que le dictionnaire simple, car on y ajoute les montants un par un. Pour seulement compter, `Counter(liste)` était au contraire plus rapide que la boucle, chez nous.

**12. Lignes 205, 214, 256, 263 et 476 : commandes non redonnées.** L'apprenante doit deviner la commande pour le fichier entier et pour `cities.py`. Remplacer « Et sur `transfers.csv`, le fichier entier : » par « Lance maintenant `python client_report.py transfers.csv`, le fichier entier : ». Avant la ligne 476, ajouter « Lance `python cities.py` et note la durée. ». Ligne 476, écrire « Écris d'abord un test dans `test_cities.py`, … » (défaut 32).

**13. Lignes 434-438 : deuxième réponse défendable pour A (défaut 18).** Un lecteur peut remplacer A par `len(transfers)`. Remplacement :

> - **A** reste : `count` change à chaque tour. Tu pourrais la remplacer par `len(transfers)`, mais ce n'est pas la sortir telle quelle.

**14. Ligne 9 : phrase de 21 mots.** Remplacement :

> **Optimiser** (*to optimize*) un code, c'est le rendre plus rapide, ou moins gourmand en mémoire. Son résultat ne change pas.

**15. Ligne 281 : temps du verbe.** « Le chapitre 7 explique pourquoi » : il n'est pas encore lu. Mettre « Le chapitre 7 expliquera pourquoi. », comme en 4.2.

## Confirmé

- **Même résultat à chaque étape** : départ, versions 1, 2 et 3 comparées sur 300 petits fichiers au hasard (0 à 29 lignes, clients répétés) et sur `small.csv` : identiques en 3.14 et 3.12. Versions 2 et 3 identiques sur le fichier entier. Fichier de 0 octet : `[]` partout. Total de 0 : `ZeroDivisionError` dans toutes les versions, donc pas de régression ; `make_data.py` n'en produit pas.
- Fichier réduit à son en-tête : `build_report` renvoie `[]`, mais le script s'arrête sur `IndexError` à cause de `report[0]`, avant comme après. La leçon ne le fait pas lancer.
- Client sans transfert et égalité : sans objet, un client n'existe que par ses transferts et rien n'est trié. L'ordre d'arrivée est couvert par le premier test.
- **Tests** : `2 passed` à chaque version ; `1 failed, 1 passed` avec la faute ; `test_cities.py` vert avant et après.
- **Nombres** : 470 lectures en 3.14 et 3.12, 469 et 3 667 clients, 36 670 000 = 3 667 × 10 000, 43e transfert, maximum 499 900 (donc 500 000 est bien absent).
- **Rapports** (PC chargé) : version 1 environ 20 à 25 fois plus rapide ; version 2 environ 2 fois ; `sum` 4 à 5,5 fois ; `Counter` avec `+=` 2 fois plus lent.
- `make_data.py` est identique à celui de la 4.1, octet pour octet ; `transfers.csv` a la même empreinte en 3.12 et 3.14 (227 819 octets).
- **Sources** : les 11 citations sont exactes dans `fabrication/pages/`, et les phrases gardent leurs nuances (« souvent », « en général », « sans garantie »). Licences conformes à `sources.yaml` : Fowler © 2002 IEEE (résumé, pas recopié), PSF v2, CC BY 4.0 pour les trois pages des Carpentries.
- **Périmètre** : ni notation O, ni NumPy, ni `lru_cache` ; pourquoi un dictionnaire est rapide est renvoyé au chapitre 7. « Nombre de tours × travail d'un tour » reste une explication, sans anticiper le chapitre 6.
- Déjà enseignés : `any`, `lambda`, `Counter`, `.get(clé, 0)`, ordre d'insertion, `:<22`, `sys.argv`, `head -n`.
- **Schéma** : lisible sur fond blanc et sur `#111827`, mêmes étapes que le texte et que le texte alternatif.
- **Format** : `contenu.py` à 0 bloquant et 0 alerte ; `sources.py` à 0 bloquant et 3 alertes, toutes de faux positifs (exemples et relevés). `ruff` au vert. Aucun code en ligne de plus de 35 caractères.
- **Glossaire** : « optimiser » n'y est pas encore ; l'entrée proposée au journal convient (catégorie B). « Boucle imbriquée » et « Counter » y sont. Les autres gras signalés sont de l'emphase.

## Non vérifié

- La version de départ sur le fichier entier (« plusieurs minutes ») : non relancée, comme demandé. Le relevé donne 399 s et 601 s sur PC très chargé. Au calme, le journal calcule environ 2 minutes.
- Les durées exactes de la leçon : PC chargé, seuls les rapports sont jugés.
- Ubuntu, WSL et un Core i3 : tous mes essais sont sous macOS.
- Le rendu dans la plateforme (`visuel.py`) : non lancé, schéma regardé seul avec `rsvg-convert`.
- Les pages en ligne : comparées à leur copie dans `fabrication/pages/`, pas relues sur le web.

Aucun fichier du dépôt n'a été modifié. Mes essais sont dans `/private/tmp/claude-501/s/905996829603/scratchpad/expert-4-5/`.
