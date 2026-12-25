# Relecture expert — `0.2/processus`

**Verdict : À corriger (1 bloquant, 2 majeurs, 3 mineurs)**

Contrôles automatiques exécutés :
- `python outils/contenu.py --lecon 0.2 processus .../lecon.mdx --details` : `0 bloquant(s), 0 alerte(s)`
- `python outils/production/sources.py .../processus` : `0 bloquant(s), 0 alerte(s)`

---

## Bloquant

- **[bloquant]** `lecon.mdx:139-147` — Sortie fausse de `python3 -m http.server 8000` sur `Ctrl+C` — L'exemple 3 indique « Exemple conforme au manuel GNU Bash (`Job Control Builtins` et `Signals`), sortie relevée le 23 décembre 2026 » et affiche `KeyboardInterrupt` seul après `^C`. Or, le code source de la bibliothèque standard Python (`http.server.test` en Python 3.11+) montre que `python3 -m http.server` intercepte `KeyboardInterrupt` et affiche `\nKeyboard interrupt received, exiting.` avant de quitter (`sys.exit(0)`), et un script Python sans gestionnaire affiche un `Traceback` complet avant `KeyboardInterrupt`. De plus, cette sortie Python ne provient pas du manuel GNU Bash. — Remplacer `KeyboardInterrupt` par la sortie réelle `Keyboard interrupt received, exiting.` (ou utiliser un script sans gestionnaire si l'on veut illustrer `KeyboardInterrupt` avec son traceback) et corriger l'attribution de la source pour la sortie Python.

## Majeur

- **[majeur]** `lecon.mdx:9` — Fait technique sans source — Le paragraphe d'introduction du mécanisme affirme que « dès que tu exécutes une commande, Linux crée un processus » et que « le noyau lui attribue sa propre zone de mémoire pour éviter qu'il ne gêne les autres programmes », sans aucun renvoi vers une source (`sources.yaml` ne contient aucune source sur la création de processus ni sur l'isolation mémoire par le noyau). — Ajouter une source officielle (documentation Linux / page man `fork(2)` ou manuel système) dans `sources.yaml` et poser le renvoi correspondant.
- **[majeur]** `lecon.mdx:42` — Fait Python sans source et imprécis — La phrase « Un script Python qui le reçoit lève une exception `KeyboardInterrupt` et s'arrête. » n'a ni renvoi ni source dans `sources.yaml`, et omet de préciser « par défaut » (un script peut intercepter `KeyboardInterrupt`, comme le fait d'ailleurs `python3 -m http.server` dans l'exemple 3). — Sourcer l'affirmation avec la documentation officielle Python (`KeyboardInterrupt`) et préciser « par défaut, s'il ne l'intercepte pas ».

## Mineur

- **[mineur]** `lecon.mdx:90-93` — Sortie de l'exemple 1 simplifiée sans avertissement — Lors de l'exécution de `python3 -m http.server 8000 &`, Python affiche également `Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...` dans le terminal, et `kill %1` déclenche l'affichage différé de `[1]+  Terminated  python3 -m http.server 8000`. Une apprenante débutante risque d'être surprise par ces lignes supplémentaires. — Mentionner brièvement que le serveur affiche son message de démarrage dans le terminal ou inclure ces lignes dans le bloc `text`.
- **[mineur]** `assets/processus-schema.svg:30-31` — Flèches du schéma perfectibles — La flèche descendante relie « Arrière-plan (&) » uniquement à la boîte centrale `kill PID`, alors que `fg` permet aussi de revenir au premier plan pour utiliser `Ctrl+C`, et que `kill -9 PID` s'applique aussi en dernier recours. — Ajouter un embranchement ou des flèches reliant la boîte « Arrière-plan (&) » aux trois options d'arrêt.
- **[mineur]** `lecon.mdx:9,40` — Termes en gras absents de `docs/glossaire.md` — `audits/tableau-faits.md` signale que `processus` et `signal` sont absents de `docs/glossaire.md` (conforme à la consigne temporaire du mainteneur de ne pas modifier `docs/glossaire.md` pendant la production). — Conserver la proposition d'ajout de `processus`, `signal` (et vérifier `PID`) dans `docs/glossaire.md` pour la passe finale.

---

## Faits non vérifiés

- Comportement interactif en conditions réelles sous Ubuntu 24.04 (Noble) de `ps aux`, `top` (touches `P`, `M`, `N`, `T`, `R`, `q`), `jobs -l`, `fg %1` et `kill %1` (l'environnement de relecture est Windows ; les vérifications ont porté sur les pages man / manuels GNU Bash archivés dans `pages/` et sur le code source Python local de `http.server`).
