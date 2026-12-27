# Relecture expert : leçon 3.2 `debogueur` (0.3, chapitre 3), 27 décembre 2026

**Verdict : aucun bloquant.** Les valeurs sont justes et les gestes correspondent à la doc. Il reste 7 points importants et 12 mineurs.
- Fichier relu : `fabrication/00-fondations/03-qualite/03-deboguer/debogueur/lecon.mdx` (numéros de ligne ci-dessous).
- La leçon fait 1 828 mots (ton chiffre, non recompté) et le plafond est 1 900. La coupe proposée en I6 finance les ajouts.

## Ce que j'ai rejoué
- **Pauses.** Les 15 relevés sont refaits avec debugpy 1.8.23, pytest 9.0.3 et pytest-cov 7.1.0, sous Python **3.14.8 et 3.12.16**. Pauses, piles et valeurs sont identiques, y compris l'arrêt sur la ligne 10 après `Maj+F11`. Le doute du journal sur 3.12 est levé : la phrase « aucun Python 3.12 sur la machine » est à corriger.
- **pytest-cov.** J'ai testé avec et sans `--cov`, avec le moteur de coverage par défaut, `ctrace` et `sysmon`, sous 3.12 et 3.14. La pause a lieu dans les 12 cas. « Notre essai ne l'a pas montré » est donc vrai, et vaut aussi pour 3.12.
- **`settings.json`.** Rejoué avec bash et `HOME=/home/awa` : JSON valide, chemin absolu correct.
- **Clés.** Les trois clés existent dans le `package.json` actuel de l'extension Python (lu ce jour). `python.defaultInterpreterPath` y a la portée `machine-overridable` : elle est donc permise dans un dossier.

## Bloquant
Aucun.

## Important

**I1. L25-27 : la leçon contredit le module 0.2.**
- Preuve : `00-fondations/02-outils/cours/05-vscode-et-markdown.mdx:274` dit que VS Code « ignore dans `.vscode/settings.json` les réglages qui pointent vers un programme externe ». Ici, on y met justement le chemin d'un programme (défaut 27).
- Ajouter L27 : « Au module 0.2, tu as vu que VS Code ignore ici certains chemins de programmes, comme `git.path`. Celui de Python est accepté, une fois le dossier approuvé. »

**I2. L27 et L51 : le réglage est présenté comme sûr, alors que la doc en fait un repli.**
- Preuve : la page « Python environments », déjà citée, le classe « Legacy setting », en 3e priorité sur 4, « Still supported. Used as fallback ».
- Un bug « not working » (microsoft/vscode-python n° 25756) a été fermé le 3 février 2026, avec un correctif d'abord en préversion.
- Mon avis : garde ce choix. D'après la doc, un `.venv` hors du dossier n'est pas cherché par défaut, donc `Python: Select Interpreter` seul risque de ne pas le montrer.
- La vérification de la barre d'état doit être un vrai point de contrôle. Remplacer L51 : « **Vérifie avant de continuer.** Ouvre `fees.py` et regarde la barre d'état, en bas : elle doit mentionner `.venv`. Sinon, tape `Ctrl+Maj+P`, lance `Python: Select Interpreter` et choisis-le. S'il n'est pas dans la liste, cette commande permet aussi de donner un chemin[^…] : copie celui qu'affiche `cat .vscode/settings.json`. »
- Le libellé « Enter Interpreter Path... » existe dans le code actuel de l'extension Python Environments (lu ce jour), mais pas dans une page citée.

**I3. L19, L27, L246 : pytest est activé avant la vérification de l'interpréteur.**
- Preuve : f34, « If you enable pytest and it is not currently installed… attempts to install it in the background ». Si le mauvais Python est choisi, la leçon déclenche elle-même le risque, et ne l'annonce qu'à la L246 par « Fais-le vite » (défauts 6 et 22).
- Remplacer L246 par : « **Correction :** choisis `.venv`, comme au début de la leçon. »
- Ajouter après la vérification (L51) : « Si VS Code propose d'installer pytest, refuse : il est déjà dans ton `.venv`. C'est le signe que VS Code emploie un autre Python. »

**I4. L193 et L302 : « Retire l'ancien point d'arrêt » ne dit ni où ni comment.**
- Preuve : `day_total.py` vient d'être remplacé en entier. L'ancienne ligne 10 est maintenant dans la docstring, et le rond a pu se déplacer. `F9` n'agit que sur la ligne du curseur. La doc donne pourtant l'endroit : « Use the BREAKPOINTS section in the Run and Debug view to enable, disable, edit, or remove breakpoints. »
- Remplacer L193 : « Retire l'ancien point d'arrêt : la section BREAKPOINTS de la vue *Run and Debug* les liste tous et permet de les retirer[^vscode-debug]. »
- L302 : « Retire tes anciens points d'arrêt dans BREAKPOINTS ».

**I5. L105 : le tableau ne dit pas que `F5` lance le débogueur.**
- Preuve : L117, L134 et L193 emploient `F5` pour lancer. La doc : « Start debugging with F5 ».
- Remplacer : `| F5 | Start Debugging, puis Continue | Lance le débogueur. Pendant une pause, avance jusqu'au prochain point d'arrêt, ou jusqu'à la fin |`

**I6. L248-256 : « le test ignore le point d'arrêt » ne traite que la cause la moins probable.**
- Preuve : pytest-cov n'a jamais bloqué la pause dans mes 12 essais. La doc, elle, demande d'abord de vérifier que le point est actif, sur une ligne exécutable et réellement atteinte.
- De plus, `--no-cov` laissé dans `settings.json` coupera aussi la mesure de couverture lancée depuis VS Code. La consigne de virgule devient fausse si l'extension a ajouté `python-envs.pythonProjects` au fichier, ce qu'elle fait après un choix manuel d'interpréteur (page « Python environments »).
- Remplacer L248-256 par : « **Symptôme 2 :** le test se lance, mais ignore le point d'arrêt. **Correction :** vérifie d'abord que le rond est rouge, dans `day_total.py`, et que sa condition est vraie pour ce test. La doc cite une autre cause : `pytest-cov`[^vscode-tests]. Nos essais du 27 décembre 2026, avec le même moteur, ne l'ont pas montrée. Si rien d'autre n'explique le problème, l'option `--no-cov`, dans le réglage `python.testing.pytestArgs`, est la solution de la doc. »

**I7. L134, L160 et L203 : deux règles sont posées, puis non suivies (défaut 34).**
- (a) L160 réserve `F11` à une fonction qui « rend un mauvais résultat ». Or l'exemple 2 entre dans `compute_fee`, dont on vient de voir qu'elle rend 220, ce qui est juste. Remplacer L144 : « `F10` a traversé `compute_fee` sans la montrer. Elle est juste : entre dedans une fois, pour apprendre le geste. »
- (b) L203 dit « Avant de corriger, garde ce cas dans un test ». L'exemple 1 et le mini-exercice 2 corrigent sans test. Ajouter L203 : « Dans l'exemple 1, nous avons corrigé tout de suite, pour apprendre les gestes. Dans un vrai projet, commence par le test. »
- Ajouter à la solution 2 : « Garde ensuite ce cas dans un test : `assert top_fee([7_000, 20_000, 1_000]) == 220`. »

## Mineur
- **M1. L107, L111 : piège de `F11`.** Hors d'une session de débogage, `F11` met VS Code en plein écran (code source de VS Code, lu ce jour). Ajouter : « Si `F11` passe en plein écran, aucun débogage n'est en cours : retape `F11`, puis lance avec `F5`. » Source à ajouter, ou à confirmer par le mainteneur.
- **M2. L193 : étape sautée.** La doc place « Select the condition type » avant la saisie. Ajouter : « Si un type de condition est demandé, prends l'expression (*Expression*). »
- **M3. L93, L140 : WATCH sans `fee`.** À la première pause, `total + fee` donne `NameError: name 'fee' is not defined` (relevé 02). Ajouter : « Tant que `fee` n'existe pas, WATCH affiche une erreur : c'est normal. »
- **M4. L27 : « La première ligne ».** La première ligne du fichier est `{`. Écrire « Le premier réglage… Le second… » (défaut 33).
- **M5. L92 : VARIABLES.** La doc dit « local and global variables for the selected stack frame ». Écrire : « montre les variables de la fonction choisie dans CALL STACK, et les variables globales ».
- **M6. L5 : lien manquant avec la leçon 3.1.** Même histoire, mêmes montants, même 347, et 3.1 vient d'enseigner le `print` aux frontières. Ajouter : « En leçon 3.1, un `print` bien placé suffisait. Ici, la valeur change à chaque tour de boucle. » Il n'y a pas d'autre répétition gênante.
- **M7. L121 : version du relevé absente.** Écrire : « relevées le 27 décembre 2026 avec Python 3.14 (identiques avec 3.12) ».
- **M8. L119 : « permet de l'éviter ».** C'est juste, mais déduit. La doc dit seulement qu'une configuration ajoutée peut être choisie, puis lancée avec `F5`. À noter comme déduction dans la table du journal.
- **M9. L111 : `Fn`, sans source.** Écrire « peuvent régler » au lieu de « règlent ».
- **M10. Glossaire.** « débogueur », « point d'arrêt », « point d'arrêt conditionnel » et « pas à pas » manquent dans `docs/glossaire.md` ; ils sont seulement proposés au journal. La fiche (L119) les classe en A, la leçon les traite en B : à trancher par l'intégrateur. À intégrer avant publication (défaut 17).
- **M11. Phrases longues.** `contenu.py` signale L9 (23 mots) et L252 (21 mots). L252 disparaît avec I6.
- **M12. Schéma.** Rendu en image : lisible, numéros et noms accordés au texte, rien ne déborde. Une réserve : « = la prochaine » est loin de sa ligne. Écrire « prochaine ligne exécutée » dans la bande jaune.

## Conforme
- **Gestes d'interface.** `F5`, `F9`, `F10`, `F11`, `Maj+F11`, `Maj+F5`, `Ctrl+Maj+D`, `Ctrl+Maj+Y`, « Python File », « Add Conditional Breakpoint », « Debug Test », `Test: Debug Test at Cursor`, « Run Without Debugging », ronds gris plein et vide : tous dans les pages citées. L'ordre « Python Debugger », puis « Python File », est celui de la doc.
- **Confiance accordée au dossier.** Conforme à la page et au module 0.0. Le dossier est créé par l'apprenante, donc le conseil est sans danger.
- **Le reste.** Aucun assistant IA mentionné, pas de `launch.json` au-delà d'une phrase, pas de pdb, tutoiement respecté, exemples locaux, citations courtes. Les mini-exercices n'ont qu'une réponse défendable.
- **`contenu.py`.** Ses 17 bloquants portent tous sur le front matter et les sections du chapitre : normal pour une leçon non assemblée.

## Gestes à essayer par le mainteneur dans VS Code, dans l'ordre (idéalement Windows 10 et WSL)
1. Coller le bloc L11-23 dans Ubuntu. La fenêtre s'ouvre avec `WSL: Ubuntu`.
2. Lire la question de confiance et cliquer sur « Yes, I trust the authors ».
3. Créer `fees.py`. La barre d'état mentionne-t-elle `.venv` **sans autre geste** ? VS Code propose-t-il d'installer pytest ?
4. Lancer `Python: Select Interpreter`. Le `.venv` est-il listé ? Quel est le libellé exact pour donner un chemin ? `settings.json` a-t-il changé ensuite ?
5. Créer `day_total.py`, curseur ligne 10, `F9` : rond rouge.
6. `F5` : noter les menus et leur ordre. La pause arrive-t-elle dès le premier lancement ?
7. Comparer la place des six zones avec le schéma. `F10` cinq fois, comparer au tableau L123-130.
8. Ajouter `total + fee` dans WATCH à la première pause, puis au deuxième tour. Même calcul dans la Debug Console.
9. `Maj+F5`, corriger, `F5` (le menu revient-il ?), `F9`, `F5` : 347 dans le terminal.
10. Exemple 2 : `F11`, lire CALL STACK, cliquer sur `total_fees`, `F10` deux fois, `Maj+F11` (ligne 10 encore surlignée ?), `F10`. Essayer aussi `F11` hors débogage.
11. Remplacer `day_total.py` : où va l'ancien point d'arrêt ? Le retirer depuis BREAKPOINTS.
12. Clic droit dans la marge, ligne 13, « Add Conditional Breakpoint » : un type est-il demandé ? Taper `amount > 100_000`, Entrée, `F5`. Pauses attendues : 200000, puis 150000.
13. Créer et enregistrer le test. L'icône apparaît-elle seule ? Clic droit, « Debug Test » : pause ligne 13, avec pytest-cov installé et sans `--no-cov`. Puis `Test: Debug Test at Cursor`.
14. Provoquer les pannes : `F5` avec `fees.py` affiché, « Run Without Debugging », point désactivé (gris plein).
15. Mini-exercice 2 en entier.

## Non vérifié
- Toute l'interface graphique, et tout essai sous Windows ou WSL : mes essais tournent sous macOS, avec le moteur seul.
- La prise en compte réelle de `python.defaultInterpreterPath` à la première ouverture avec la version stable actuelle.
- Le comportement exact si pytest manque : la doc parle d'une installation en arrière-plan, alors que le code actuel de l'extension contient aussi une demande à l'utilisateur.
- « Debug Test » passe par un plugin de l'extension. Je n'ai rejoué que `python -m pytest` sous debugpy.
- La place de l'ancien point d'arrêt après remplacement du fichier.

Essais : `/private/tmp/claude-501/s/905996829603/scratchpad/ch3/exp-debogueur/` (`out312/`, `out314/`, `full.png`). Aucun fichier du dépôt modifié, aucun commit.

Sources lues en ligne le 27 décembre 2026 :
- [vscode-python n° 25756](https://github.com/microsoft/vscode-python/issues/25756)
- [vscode-python-environments n° 833](https://github.com/microsoft/vscode-python-environments/issues/833)
- [package.json de vscode-python](https://raw.githubusercontent.com/microsoft/vscode-python/main/package.json)
- [localize.ts de vscode-python-environments](https://raw.githubusercontent.com/microsoft/vscode-python-environments/main/src/common/localize.ts)
- [testConfigurationManager.ts de vscode-python](https://raw.githubusercontent.com/microsoft/vscode-python/main/src/client/testing/configuration/pytest/testConfigurationManager.ts)
- [windowActions.ts de VS Code](https://raw.githubusercontent.com/microsoft/vscode/main/src/vs/workbench/browser/actions/windowActions.ts)
