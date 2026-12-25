# Journal de fabrication — `0.1/os-sys`

## Plan

- **Décisions** : ancrer la leçon à Ouagadougou avec Moussa (script d'export de factures d'une coopérative de mangues en FCFA). Couvrir toutes les notions demandées : `os.getcwd()`, `os.environ` (capture au premier import, majuscules sous Windows), `os.getenv()`, `sys.argv` (indice `0` vs `1:`), `sys.platform` / `os.name`, `sys.version` vs `sys.version_info`, `sys.stderr` et `sys.exit()` (`SystemExit`, code `0` vs `1..127`, exécution des blocs `finally`).
- **Écarté** : `os.listdir()`, `os.walk()`, `os.makedirs()` (déjà traités au chapitre 13 `os-shutil`), ainsi que `argparse` (traité au chapitre 19 `argparse`).
- **Doutes** : aucun doute technique ; tous les faits s'appuient sur la documentation officielle Python 3 (`library/os.html` et `library/sys.html`).

## Rédaction

- **Structure** : problème de Moussa à Ouagadougou → présentation de `os` et `sys` + analogie du guichet → schéma SVG → `os.getcwd()` → `os.environ` et `os.getenv()` → Exemple 1 → `sys.argv` → `sys.platform`, `os.name`, `sys.version` et `sys.version_info` → `sys.stderr` et `sys.exit()` → Exemple 2 → 2 `<Erreur>` → 2 `<MiniExercice>` → À retenir → `<Vocabulaire>`.
- **Écarté** : création réelle de sous-processus (`subprocess`) pour démontrer l'héritage de `os.environ`, hors portée du chapitre 18.
- **Doutes** : vérifier le nombre exact de mots de prose (1 200 à 2 000 mots), la longueur des phrases (<= 20 mots) et les sorties exactes avec `contenu.py --executer`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le module `os` parle au système d'exploitation (dossier courant, variables du système). » | f1, f5 |
| « Le module `sys` parle à l'interpréteur Python lui-même (arguments reçus, version, plateforme, arrêt du script). » | f7, f8, f10, f11 |
| « Cette image a une limite : modifier `os.environ` en Python ne change pas le shell après la fin du script. » | f2 |
| « La fonction `os.getcwd()` (*get current working directory*) renvoie ce dossier sous forme de chaîne de caractères. » | f5 |
| « En Python, `os.environ` est un objet dictionnaire dont les clés et les valeurs sont des chaînes de caractères. » | f1 |
| « Il est capturé au premier import du module `os`, en général au démarrage de Python. » | f2 |
| « Si un autre programme modifie l'environnement ensuite, `os.environ` ne le voit pas. » | f2 |
| « En revanche, si tu modifies `os.environ` dans ton script, le changement reste visible pour ton programme et les sous-processus qu'il lance. » | f2 |
| « D'abord, sous Windows, Python convertit automatiquement les clés en majuscules lors de la lecture, de l'écriture ou de la suppression. » | f3 |
| « Écrire `os.environ["coop_mode"]` sous Windows crée en réalité la clé `"COOP_MODE"`. » | f3 |
| « Pour éviter ce plantage, utilise `os.getenv(cle, defaut=None)`. » | f4 |
| « Cette fonction renvoie la valeur de la variable si elle existe, ou la valeur par défaut sinon. » | f4 |
| « Par défaut, elle renvoie `None`. » | f4 |
| « Python range ces morceaux dans la liste `sys.argv`. » | f7 |
| « Le premier élément `sys.argv[0]` contient toujours le nom du script tel qu'il a été appelé. » | f7 |
| « Selon le système, ce nom peut être un chemin complet ou juste le nom du fichier. » | f7 |
| « Si tu lances Python avec l'option `-c`, `sys.argv[0]` vaut `"-c"`. » | f7 |
| « En mode interactif sans fichier, `sys.argv[0]` vaut la chaîne vide `""`. » | f7 |
| « `os.name` donne une famille large du système importé : `'posix'` sur Linux et macOS, `'nt'` sur Windows. » | f6 |
| « `sys.platform` donne une information plus fine : `'linux'` sous Linux, `'win32'` sous Windows (même en 64 bits), `'darwin'` sous macOS. » | f6, f10 |
| « `sys.version` contient une chaîne lisible avec la version de Python et des détails de compilation. » | f8 |
| « La documentation officielle déconseille d'analyser la chaîne `sys.version` pour tester la version en code. » | f8 |
| « Utilise plutôt `sys.version_info`, un tuple de cinq composants (`major`, `minor`, `micro`, `releaselevel`, `serial`). » | f9 |
| « Tu peux comparer ce tuple directement, comme `sys.version_info >= (3, 11)`, ou lire `sys.version_info.major`. » | f9 |
| « La fonction `print()` écrit par défaut sur la sortie standard `sys.stdout`. » | f14 |
| « L'interpréteur envoie ses propres messages d'erreur vers un second flux : **stderr** (`sys.stderr`, la sortie d'erreur standard). » | f14 |
| « Pour arrêter un script avant la fin et prévenir le shell, appelle `sys.exit(code)`. » | f11 |
| « Un **code de sortie** (*exit code*) de `0` (ou `None`) signale un succès au terminal. » | f11, f12 |
| « Tout entier non nul, en pratique entre `1` et `127`, signale une erreur. » | f12 |
| « Sous Unix, le code `2` sert souvent aux erreurs de syntaxe de commande et `1` aux autres erreurs. » | f12 |
| « Tu peux aussi passer une chaîne de texte directement, comme `sys.exit("Argument manquant")`. » | f11, f12 |
| « Python affiche alors ce texte sur `sys.stderr` et termine avec le code `1`. » | f12 |
| « Techniquement, `sys.exit()` lève l'exception `SystemExit`. » | f11, f13 |
| « Comme c'est une exception, les blocs `finally` et les gestionnaires `with` s'exécutent bien pour nettoyer les fichiers ouverts avant l'arrêt. » | f13 |
