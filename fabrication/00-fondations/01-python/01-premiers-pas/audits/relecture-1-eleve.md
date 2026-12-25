# Relecture élève — Module 0.1, chapitre 1 (`01-premiers-pas.mdx`)

**Persona :** Awa, 19 ans, Bafoussam, bac scientifique, aucune expérience en code avant cette formation, Windows 10 + WSL (Ubuntu), Core i3 / 8 Go RAM / sans GPU, forfait mobile 2 Go/semaine, apprentissage en autonomie totale.
**Acquis supposés :** module `0.0` uniquement (installation d'Ubuntu/WSL, Python, Git, VS Code, `.venv`, `pwd`, `ls`, `cd`).
**Fichier relu :** `00-fondations/01-python/cours/01-premiers-pas.mdx` (2 322 lignes, lu intégralement dans l'ordre).
**Tests effectués :** tous les exemples Python, cas d'erreur, appels à `help()` et cas REPL vérifiés localement sous Python 3.13.4.

---

## Liste des blocages et remarques

### Bloquant

Aucun point bloquant : j'ai pu suivre les 8 leçons de bout en bout, comprendre chaque notion, exécuter les exemples et réussir tous les mini-exercices sans ouvrir quoi que ce soit d'extérieur.

### Gênant

- **[gênant]** `01-premiers-pas.mdx:89, 327, 571, 836, 1174, 1463, 1723, 1988` — Les 8 schémas pointent vers `./assets/<nom>-schema.svg` alors que le fichier `01-premiers-pas.mdx` est dans `cours/` et que les fichiers SVG se trouvent dans `00-fondations/01-python/assets/` (`../assets/`). Quand je lis le cours directement dans VS Code ou sur GitHub, aucune des 8 images ne s'affiche (seul le texte alternatif apparaît) — corriger les liens en `../assets/...` (ou placer une copie/résolution adaptée) pour que les schémas soient visibles dans le dépôt.
- **[gênant]** `01-premiers-pas.mdx:341, 368, 600, 690, 733, 2204` — Le mot technique **shell** est utilisé à six reprises (« rend la main au shell », « retrouver ton shell », « dans le shell ») sans jamais être défini dans le cours ni dans `<Vocabulaire>`. Avec seulement les acquis de `0.0`, je connais « terminal » mais pas « shell », et je me demande si c'est un autre logiciel ou une autre fenêtre — gloser « au terminal (le *shell*) » à la première apparition (ligne 341) et ajouter l'entrée dans `<Vocabulaire>`.
- **[gênant]** `01-premiers-pas.mdx:319, 323, 358, 462` — Quelques gestes pratiques de VS Code et du terminal ne sont pas rappelés alors que le module `0.0` ne couvre que `pwd`, `ls`, `cd` : comment ouvrir le terminal intégré dans VS Code (menu `Terminal > New Terminal` ou raccourci), comment créer le dossier `~/projets/essais` (la commande `mkdir` et le sens de `~` ne sont pas expliqués), et comment réactiver `.venv` si `python` répond `command not found` (ligne 462 dit « active ton environnement virtuel `.venv` » sans rappeler `source .venv/bin/activate`, même si `python3` dépanne) — ajouter ces rappels en une ligne chacun.
- **[gênant]** `01-premiers-pas.mdx:547, 580, 613, 658, 757` — Les énoncés écrivent les montants à la française avec une espace (`5 000`, `15 000`, `18 500`, `6 250`), alors qu'en Python il faut écrire `18500` sans espace sous peine de `SyntaxError`. Ce piège n'est jamais signalé dans la leçon 3 : une débutante habituée à la notation scolaire francophone risque de taper `3 * 18 500` et de ne pas comprendre l'erreur — ajouter une remarque explicite sur l'interdiction des espaces dans les nombres.
- **[gênant]** `01-premiers-pas.mdx:745` — Dans le mini-exercice `mode-interactif-1`, la troisième ligne `>>> _ + 250` donne `1000.0` (et non `1000`), car `_` vaut `750.0`. La leçon a bien dit que la division `/` renvoie toujours un décimal (`750.0`), mais n'a jamais dit qu'additionner un décimal et un entier donne aussi un décimal — préciser en une phrase dans la section calculatrice qu'un calcul qui contient un nombre décimal reste décimal.
- **[gênant]** `01-premiers-pas.mdx:1477` — La phrase « Pour commenter une ligne qui contient `#` dans du texte, place un second `#` après le guillemet fermant. Tout ce qui précède ce guillemet reste du texte. Tout ce qui suit le `#` extérieur est ignoré. » est déroutante. En Python, « commenter une ligne » signifie la désactiver en mettant `#` au *début* de la ligne (comme expliqué ligne 1498). Ici, la phrase veut parler d'ajouter un **commentaire en ligne** à la fin d'une ligne qui contient déjà `#` dans une chaîne — reformuler en « Pour ajouter un commentaire en fin de ligne après un texte qui contient `#`... ».
- **[gênant]** `01-premiers-pas.mdx:1986, 2051` — À la ligne 2051, l'exemple affirme qu'après `help(print)`, Ibrahima « quitte la fiche avec la touche `q` ». Or la sortie complète de `help(print)` ne fait que 14 lignes (vérifié sous Python 3.13.4) : sur un terminal de taille normale, le pager (`--More--` ou `:`) ne s'ouvre pas et Python rend directement l'invite `>>>`. Si je tape `q` devant `>>>`, j'obtiens `NameError: name 'q' is not defined` — préciser « si la fiche s'arrête sur `:` ou `--More--`, appuie sur `q` ; sinon, `>>>` revient tout seul ».

### Confort

- **[confort]** `01-premiers-pas.mdx:207` — « Les guillemets français (`« »`) aussi [sont refusés]. » On pourrait croire qu'il est interdit d'écrire `«` *à l'intérieur* d'une chaîne comme `print("Il dit « bonjour »")`. Préciser « pour délimiter un texte ».
- **[confort]** `01-premiers-pas.mdx:345, 1142, 1718` — L'expression « lève une exception / lève une `SyntaxError` » utilise le verbe *lever* au sens technique sans l'introduire. À la première apparition (ligne 345), écrire « déclenche (on dit *lève*) l'exception `KeyboardInterrupt` » éviterait une hésitation.
- **[confort]** `01-premiers-pas.mdx:351, 355` — Les notions de « module » (au sens fichier importé en Python), « bibliothèque standard » et « identifiants » sont mentionnées avant d'être enseignées ; cela reste compréhensible dans le contexte, mais une tournure plus simple (« quand un autre script Python l'utilise ») serait plus fluide au chapitre 1.
- **[confort]** `01-premiers-pas.mdx:424` — « elle donne le path relatif du script » : le mot anglais *path* apparaît avant d'être traduit par « chemin » à la ligne 430, et « relatif » n'est pas expliqué (« relatif à ton dossier actuel »).
- **[confort]** `01-premiers-pas.mdx:472` — « choisis Rename » : si l'interface de VS Code est en français, le menu affiche « Renommer ». Indiquer les deux (`Rename` / `Renommer`).
- **[confort]** `01-premiers-pas.mdx:584, 594` — Dans la leçon 3, `float` apparaît entre parenthèses (ligne 584) avant sa présentation en leçon 5, et « Ne lui attribue jamais de valeur avec `=` » (ligne 594) anticipe la leçon 4 sur les variables. Rien de bloquant, mais un mini-renvoi « (tu verras `=` à la leçon suivante) » rassurerait.
- **[confort]** `01-premiers-pas.mdx:1123` — « Chaque objet possède trois choses : une identité, un **type** et une valeur. » L'« identité » n'est jamais expliquée même brièvement (par exemple « son identifiant unique en mémoire »), ce qui laisse une petite question en suspens.
- **[confort]** `01-premiers-pas.mdx:1212` — « le type `bool` (`True` et `False`) est un sous-type du type `int` » : la règle paraît arbitraire tant qu'on n'ajoute pas en une demi-phrase que Python représente `True` par `1` et `False` par `0`.
- **[confort]** `01-premiers-pas.mdx:1992` — Dans `print(*args, sep=' ', end='\n', file=None, flush=False)`, expliquer en cinq mots que `*args` désigne la suite des valeurs passées à `print` éviterait de se demander à quoi sert l'étoile `*`.
- **[confort]** `01-premiers-pas.mdx:2110` — « La commande `help("keywords")` liste tous les mots réservés de Python, en minuscules. » En testant la commande, les trois premiers (`False`, `None`, `True`) commencent par une majuscule — corriger en « presque tous en minuscules (sauf `False`, `None` et `True`) ».
- **[confort]** `01-premiers-pas.mdx:2218` — Le titre `<Erreur titre="TypeError: can only concatenate str (not &quot;int&quot;) to str">` laisse voir `&quot;int&quot;` brut lors de la lecture du `.mdx` dans VS Code ou GitHub.
- **[confort]** `01-premiers-pas.mdx:2251-2280` — Les termes `interpréteur` (*interpreter*), `shell` et `traceback` (pourtant expliqués ou utilisés dans le chapitre) manquent dans le tableau `<Vocabulaire>`.
- **[confort]** `01-premiers-pas.mdx:2282-2322` — Les notes de bas de page contiennent plusieurs doublons entre la leçon 1 et les leçons 2–8 (`[^docs-python-fr-interpreter]` / `[^python-interpreter]`, `[^docs-python-fr-errors]` / `[^python-errors]`, `[^docs-python-lexical]` / `[^python-lexical]`, `[^pep-8]` / `[^pep-0008]`, `[^python-introduction]` / `[^python-tutorial-intro]`).

---

## Vérification des exemples et sorties dans le terminal

Tous les exemples de code exécutables (leçons 1 à 8) et tous les messages d'erreur cités ont été testés avec **Python 3.13.4** :

- Tous les scripts valides affichent exactement la sortie attendue.
- La commande `python -c "print('Bonjour Sandaga')"` fonctionne sous PowerShell comme annoncé.
- Tous les messages d'erreur (`SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?`, `SyntaxError: '(' was never closed`, `SyntaxError: invalid syntax. Perhaps you forgot a comma?`, `SyntaxError: unterminated string literal (detected at line ...)`, `SyntaxError: invalid character '“' (U+201C)`, `SyntaxError: invalid decimal literal`, `NameError` avec suggestion `Did you mean: ...?`, `TypeError: can only concatenate str (not "int") to str`, `TypeError: isinstance() arg 2 must be a type, a tuple of types, or a union`, `TypeError: type() takes 1 or 3 arguments`) correspondent exactement à la sortie de Python 3.13.4.
- En mode interactif, `12,5 + 2` affiche bien `(12, 7)`, et `help(print)` / `help(isinstance)` correspondent mot pour mot aux extraits montrés (à la nuance près de la longueur de `help(print)` qui ne déclenche pas toujours le pager, et des trois mots-clés avec majuscule dans `help("keywords")`).

---

## Mini-exercices (faits avant de lire les solutions)

Tous les mini-exercices étaient faisables avec les notions déjà enseignées (avec la petite réserve notée en `gênant` sur `750.0 + 250 -> 1000.0` dans `mode-interactif-1`).

| Mini-exercice | Statut | Remarque |
| --- | --- | --- |
| `premier-programme-1` | Réussi | Code à 3 `print` exact et justification correcte sur l'apostrophe dans `'Cahier d'Ibrahima'`. |
| `premier-programme-2` | Réussi | Prévision exacte des 5 lignes (avec la ligne vide) et distinction code/écran pour `"500"`. |
| `executer-script-1` | Réussi | Étape 2 (`Ctrl+S`), point rond sur l'onglet, `pwd` puis `ls`. |
| `executer-script-2` | Réussi | Choix de `ventes_mars.py`, justification des 3 autres, script avec `#` et commande `python sandaga/bissap_jour.py`. |
| `mode-interactif-1` | Réussi | Résultats `3000`, `750.0`, `1000.0` et sortie WSL (`quit()` ou `Ctrl+D`) corrects (règle `float + int -> float` mériterait d'être explicitée avant). |
| `mode-interactif-2` | Réussi | Session REPL avec `_` puis script `depenses_cotonou.py` avec parenthèses. |
| `variables-1` | Réussi | Création, premier calcul, réaffectation de `portion_price` et recalcul de `daily_revenue`. |
| `variables-2` | Réussi | Statut Python et conformité PEP 8 exacts pour les 5 noms. |
| `type-isinstance-1` | Réussi | Quatre appels `type()` et `isinstance(price_per_kg, (int, float))`. |
| `type-isinstance-2` | Réussi | `False`, `True`, `True`, `True` avec les 4 justifications exactes (y compris `bool` sous-type de `int`). |
| `commentaires-1` | Réussi | Deux lignes affichées (`Étal #1 - Fatou` et `Prix : 125 FCFA`), `#` dans la chaîne bien conservé. |
| `commentaires-2` | Réussi | Suppression des commentaires redondants et ajout de deux commentaires utiles (unité FCFA + règle des 15 % au-delà de 100 pages). |
| `erreurs-debutant-1` | Réussi | `NameError` (casse), `SyntaxError` (guillemet non fermé), `NameError` (ordre des lignes) + corrections. |
| `erreurs-debutant-2` | Réussi | `SyntaxError` signalée en premier avant `NameError`, et script corrigé. |
| `aide-1` | Réussi | Explication de l'appel `type()` évalué avant `help` et correction `help(type)`. |
| `aide-2` | Réussi | Combinaison de `sep=" | "` et `end=" "` sur le premier `print`, puis `print("(OK)")`. |

**Indices utilisés :** sans objet (lecture de cours et mini-exercices uniquement).

---

## Bilan d'Awa

Après ce premier chapitre, je sais créer un script Python dans un fichier `.py` avec VS Code, l'enregistrer et le lancer depuis le terminal ; utiliser le mode interactif (REPL) comme calculatrice rapide ; créer et mettre à jour des variables en `snake_case` ; vérifier le type d'une valeur avec `type()` et `isinstance()` ; expliquer mes choix avec des commentaires `#` ; diagnostiquer une `SyntaxError` ou une `NameError` en lisant un traceback de bas en haut ; et consulter `help()` hors ligne sans consommer mon forfait.
