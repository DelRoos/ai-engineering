# Journal de production — `0.1/try-except`

## Plan

### Décisions
- La leçon se concentre exclusivement sur `try` / `except TypeErreur:` et `except TypeErreur as err:`, ainsi que sur le ciblage précis des exceptions (et le refus du `except:` nu).
- Les notions suivantes du chapitre 14 (`plusieurs-exceptions`, `else-finally`, `raise`, `exceptions-perso`) sont volontairement laissées de côté pour respecter le découpage « une notion à la fois ».
- Fil rouge repris : Fatou et Ibrahima au marché de Sandaga (Dakar), avec des quantités de beignets et des prix en FCFA.
- Trois nouveaux termes proposés pour `docs/glossaire.md` : `try` (catégorie A), `except` (catégorie A), `gestionnaire d'exception` (catégorie B). Les autres termes utilisés (`exception`, `ValueError`, `KeyboardInterrupt`, `NameError`, `clause`, `traceback`) sont déjà dans le glossaire.

### Écarté
- Pas d'exemple avec plusieurs `except` ni `else`/`finally` (notions 14.3 et 14.4).
- Pas de `class` (chapitre 15) ni de `input()` interactif non exécutable (remplacé par des chaînes simulées pour que tous les exemples tournent automatiquement).

### Doutes
- Aucun doute technique : tous les faits s'appuient sur la documentation officielle Python (`tutorial/errors.html`, `reference/compound_stmts.html`) et `PEP 8`.

## Rédaction

### Décisions
- Analogie du disjoncteur dédié sur la prise d'un moulin électrique, avec sa limite explicite (un disjoncteur coupe jusqu'au réarmement, `except` exécute un plan de secours et poursuit le programme).
- Schéma SVG `assets/try-except-schema.svg` en `viewBox="0 0 400 360"` avec numérotation 1 à 5 reprise mot pour mot dans la liste du mécanisme.
- Tous les blocs Python sont autonomes, conformes à PEP 8, avec commentaires en français et sorties vérifiées.

### Écarté
- Aucun bloc `# ne pas exécuter` nécessaire : toutes les saisies sont simulées par des variables de type `str` ou des appels de fonction.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Quand Fatou tape une lettre par erreur à la place d'un nombre, `int()` échoue et lève une exception... » | f1 (rappel notion `lire-erreur`, `python-doc-errors`) |
| « 1. Python entre dans la clause `try`... » | f1 |
| « 2. Si aucune erreur ne survient pendant ce bloc, Python saute entièrement le bloc `except`... » | f2 |
| « 3. Si une exception survient dans le bloc `try`, Python arrête immédiatement ce bloc... » | f3 |
| « 4. Python regarde alors le type d'exception écrit après `except`... » | f3 |
| « 5. Si le type de l'erreur ne correspond pas à celui écrit après `except`... » | f4 |
| « Il attrape aussi les exceptions levées à l'intérieur des fonctions appelées depuis ce bloc `try`. » | f5 |
| « Tu peux récupérer l'objet exception dans une variable en ajoutant `as` suivi d'un nom... » | f6 |
| « Les exceptions intégrées de Python savent s'afficher directement quand tu les passes à `print(err)`. » | f6 |
| « Dès que Python sort du bloc `except`, il efface automatiquement cette variable... » | f7 |
| « Python autorise techniquement d'écrire `except:` tout seul... » | f9 |
| « Pourtant, la règle officielle de style PEP 8 déconseille fortement cette pratique. » | f10 |
| « En Python, toutes les erreurs normales de programme héritent d'une base nommée `Exception`... » | f8 |
| « C'est le cas de `SystemExit` ... et de `KeyboardInterrupt`... » | f8 |
| « Un `except:` nu équivaut à écrire `except BaseException:` : il attrape aussi `KeyboardInterrupt`... » | f10 |
| « Les recommandations officielles conseillent donc de cibler uniquement les types d'exceptions prévus... » | f11 |
| « Pour la même raison, garde toujours le bloc `try` le plus court possible. » | f12 |
| « Une clause `except:` sans nom d'exception attrape toutes les exceptions, y compris `KeyboardInterrupt` et `NameError`. » | f10 |
| « Plusieurs opérations différentes sont placées dans le même `try`... » | f12 |
