# Journal de fabrication — `0.3/debogueur`

## Recherche — 27 décembre 2026

### Décisions
- Pages déjà lues par l'intégrateur, relues : VS Code « Debug code », « Python debugging », « Python testing ». Ajoutées : « Python environments », « Python settings reference », wiki `vscode-python` « Setting descriptions ». « Workspace Trust » avait été lue le 3 décembre pour le module 0.0 : sa date de consultation reste celle-là.
- Une recherche en français et une en anglais. Aucune page officielle de VS Code en français n'est apparue.

### Écarté
- Microsoft Q&A (libellé « Enter interpreter path ») : réponse d'un forum. La leçon dit seulement que la commande permet de donner un chemin (wiki).
- Tutoriel Python de VS Code (lu le 1er décembre) : il n'apporte rien de plus.

### Doutes
- Le wiki peut être ancien ; la page « Python environments » ne parle pas de la saisie d'un chemin. D'où le réglage écrit avant l'ouverture, qui évite ce geste.

## Plan — 27 décembre 2026

### Décisions
- Interpréteur : `python.defaultInterpreterPath` dans `.vscode/settings.json`, créé dans le terminal **avant** `code .`. Ce réglage n'est lu qu'à la première ouverture du dossier (f28, f29). Le bloc de préparation commun est donc suivi, mais `code .` vient en dernier.
- Le même fichier active pytest : cela évite le bouton « Configure Python Tests » et ses menus.
- Un seul programme pour les trois exemples ; le test part du bug de l'exemple 3.

### Écarté
- `launch.json` (une phrase), points d'arrêt rares, logpoints, « Set Value », « Add to Chat », pdb.

### Doutes
- aucun autre.

## Rédaction — 27 décembre 2026

### Décisions
- **L'interface de VS Code n'a pas été essayée.** Libellés, touches et zones viennent de la doc.
- **Les valeurs des pauses sont relevées** avec debugpy 1.8.23, le moteur de l'extension Python Debugger (f21), piloté par un petit script qui parle le même protocole que VS Code (DAP) : points d'arrêt, condition, F10 (`next`), F11 (`stepIn`), Maj+F11 (`stepOut`), F5 (`continue`), expression WATCH. Python 3.14.8, pytest 9.0.3, pytest-cov 7.1.0, macOS. Le moteur a été installé dans un environnement temporaire, hors du dépôt.
- Les fichiers sont tirés du texte de la leçon et rejoués dans l'ordre (`audits/releves/01` à `15`). Le dossier temporaire y est remplacé par `/home/awa/frais-debogueur` ; `platform darwin` y reste. Aucune de ces lignes n'est montrée dans la leçon.
- La pile de l'exemple 2 est recomposée depuis le relevé 04 : noms seuls, un par ligne.
- pytest-cov : la doc dit que VS Code ne s'arrête pas s'il est installé (f35). Relevé 08 : la pause a lieu, pytest-cov installé et sans `--cov`. La leçon rapporte la doc, dit que nos essais ne le montrent pas, et cite `--no-cov` en dernier recours. Relevé 09 : le test s'arrête aussi avec `--no-cov`.
- Point conditionnel sur la ligne 13 et non 15 : la ligne 15 ne concerne déjà que les gros montants, la condition n'y servirait à rien.
- `settings.json` : le bloc a été joué avec bash et `HOME=/home/awa` ; le JSON obtenu est valide.

### Écarté
- `NameError` dans WATCH à la première pause (`fee` n'existe pas encore) : juste, mais un détail de plus.

### Doutes
- Gestes d'interface non essayés : prise en compte de `python.defaultInterpreterPath` à la première ouverture sous WSL ; menus de `F5` ; clic droit dans la marge ; icône du test et « Debug Test » ; ordre des zones ; affichage de `.venv` dans la barre d'état.
- Relevés refaits par la relecture expert avec Python 3.12.16 : mêmes pauses, piles et valeurs, y compris après `Maj+F11`. Aucun doute restant sur ce point.
- La fiche classe « débogueur » et « point d'arrêt » en A ; les règles communes les écrivent en français avec l'anglais entre parenthèses, donc B. J'ai suivi les règles communes.
- « Sur certains PC portables, ces touches règlent le son » : connaissance courante, sans source.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le programme affiche 50 » ; « le terminal affiche 347 » | relevés 01 et 03 |
| « Le débogueur, lui, emploie l'interpréteur choisi dans VS Code » | f24 |
| « Or VS Code cherche les `.venv` dans le dossier ouvert » | f26 |
| « Le premier donne l'interpréteur… » | f28, f29 |
| « Le second active pytest » | f36 |
| « Sinon, VS Code bloque ou limite le débogage… » | f31 |
| « choisis-le avec `Python: Select Interpreter` » | f27 ; module 0.0 |
| « cette commande permet aussi de donner un chemin » | f30 |
| « La ligne surlignée n'est pas encore exécutée » | f3 |
| « La barre de débogage apparaît… » | f10 |
| VARIABLES, WATCH, CALL STACK, Debug Console | f4, f5, f6, f7 |
| « tape `Ctrl+Maj+D` » ; « `Ctrl+Maj+Y` » | f9, f8 |
| Tableau des touches | f1, f41, f11, f12, f13, f14, f15 |
| « Un rond rouge apparaît dans la marge » | f2 |
| « Python File : il lance le fichier affiché » | f22 |
| « le débogueur vient avec l'extension Python » | f21 |
| « Ce menu peut revenir à chaque lancement » | f23 (déduction : aucun fichier n'est créé) |
| Tableau des pauses de l'exemple 1 ; `total + fee` vaut 297 | relevé 02 |
| Exemple 2 : pile, valeurs, retour sur la ligne 10 | relevé 04 |
| « Par défaut, le débogueur ne s'arrête que dans ton code » | f25 |
| « ne met en pause que si une condition est vraie » ; « Add Conditional Breakpoint » | f16, f17 |
| « Le programme en affiche 1 932 » ; 5 012 | relevés 05 et 10 |
| « La première pause arrive au cinquième tour… » | relevé 06 |
| « `assert 220 == 1980` » ; « `1 passed` » | relevés 07 et 11 |
| « « Debug Test » ne le fait pas pour toi » | f37 |
| « Fais un clic droit dessus et choisis « Debug Test » » | f32 |
| « `Test: Debug Test at Cursor` » | f33 |
| « `total_fees` est maintenant appelée par `test_discount` » | relevé 08 |
| « Run Without Debugging » ; rond gris plein ou vide | f18, f19, f20 |
| « `F5` a lancé ce fichier, qui ne fait que définir… » | relevé 15 |
| « Si VS Code propose d'installer pytest… » | f34 ; la demande à l'utilisateur vient du code de l'extension, lu par l'expert |
| « VS Code ignore ici certains chemins… » | module 0.2, chapitre 5 |
| « Celui de Python est accepté… » | f28 ; portée `machine-overridable` relevée par l'expert |
| « Tant qu'une variable n'existe pas… une erreur » | relevé 02 |
| « Si `F11` passe en plein écran » | f38 ; « aucun débogage n'est en cours » est une déduction |
| « la section BREAKPOINTS… » | f39 |
| « Si un type de condition est demandé… » | f40 |
| « `launch.json` permet de l'éviter » | déduction : une configuration ajoutée se lance avec `F5` |
| « La doc prévient qu'il empêche les pauses » ; notre essai | f35 ; relevé 08 |
| Mini-exercices 1 et 2 | relevés 12, 13 et 14 |

## Corrections — 27 décembre 2026, après la relecture expert

- I1 à I7 appliqués. I2 : la barre d'état est un point de contrôle, avec quatre gestes de secours. I6 : version courte, `settings.json` n'est plus modifié.
- M1 à M9, M11 et M12 appliqués. M1 a sa source : page « Custom Layout ». M10 : décision de l'intégrateur, catégorie B, termes déjà au glossaire.
- Aucun refus. Pour rester sous 1 900 mots : le récit des `print` répétés (déjà en 3.1), la phrase sur la place des zones et quelques redites sont coupés.
- Fichiers de la leçon rejoués après correction : mêmes pauses et mêmes valeurs que dans `audits/releves/`.

## Glossaire proposé

« debug (le), débugger » existe déjà, avec « débogage » et « déboguer ».

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| débogueur (le) | B | *debugger* | Outil qui lance un programme, le met en pause où tu veux, et montre alors ses variables et sa pile d'appels | « di-beu-gueur » | 0.3 |
| point d'arrêt (le) | B | *breakpoint* | Marque posée sur une ligne : le débogueur met le programme en pause juste avant de l'exécuter | « brèk-poïnt » | 0.3 |
| point d'arrêt conditionnel (le) | B | *conditional breakpoint* | Point d'arrêt qui ne met en pause que si une condition est vraie | — | 0.3 |
| pas à pas (le) | B | *step*, *stepping* | Façon d'avancer dans un programme en pause, une ligne à la fois | « stèp » | 0.3 |
