# Relecture expert : 0.3 / `pdb`

**Verdict : aucun bloquant, 6 importants, 11 mineurs.** Les blocs `text` de la leçon correspondent à mon rejeu en Python 3.14.8, avec le chemin adapté et sans les questions de sortie. En 3.12.16, l'écran d'Awa diffère sur 4 points, et une phrase de la leçon y est fausse (I1).

Tout est rejoué dans l'ordre de la leçon, dans un pseudo-terminal, avec pytest 9.0.3. Les relevés sont dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch3/exp-pdb/` : `v312.txt` et `v314.txt` (scripts `drive.py` et `extra.py`, dont la sortie n'a pas été gardée en fichier).

Fichier relu : `fabrication/00-fondations/03-qualite/03-deboguer/pdb/lecon.mdx`

## Ce qu'Awa verra en 3.12 (Ubuntu 24.04)

| Geste | 3.12.16 | 3.14.8 |
| --- | --- | --- |
| Arrêt sur `breakpoint()` (ex. 1) | `cash.py(22)` puis `-> cash = cash + change` | `cash.py(21)` puis `-> breakpoint()` |
| `q` après `breakpoint()` | aucune question, traceback, `bdb.BdbQuit`, code 1 | `Quitting pdb will kill the process. Quit anyway? [y/n]`, code 1 |
| Entrée vide juste après un `c`, avec `breakpoint()` | **ne fait rien** : `(Pdb)` revient, `n` vaut toujours 2 | répète `c` : `n` passe à 3 |
| `q` en post-mortem (`python -m pdb`) | `Post mortem debugger finished. The …cash.py will be restarted`, retour ligne 1, **second `q` nécessaire** | sort au premier `q` |
| Ex. 2 (`b 20, n == 3`, `s`, `n`, `n`, `l`, `c`, `q`) | identique | identique |
| Ex. 3 (`w`, `u`, `u`, `p n, line`, `d`) | identique, sauf les lignes internes | identique |
| `pytest --pdb` | identique ; `q` ne demande rien | identique ; `q` ne demande rien |
| `breakpoint()` sous pytest, puis `q` | ligne suivante montrée ; pas de question ni de `BdbQuit` | ligne `breakpoint()` ; pas de question |
| Mini-exercice 2 | `notes.py(10)`, `-> for note in NOTES:` ; mêmes valeurs | `notes.py(13)`, `-> breakpoint()` ; mêmes valeurs |

En 3.13, d'après le relevé 13 de l'auteur, le post-mortem se quitte au premier `q`.

## Bloquant

Aucun.

## Important

**I1. Ligne 140 : « Après `c`, en revanche, tu sautes un arrêt sans le vouloir » est faux en 3.12 avec `breakpoint()`.**
- Preuve : `c`, Entrée, `p n` donne `2` en 3.12 et `3` en 3.14. Avec `python -m pdb` et `b 20`, Entrée répète bien `c` dans les deux versions.
- Explication probable (non vérifiée dans le code source) : 3.12 ouvre un nouveau pdb à chaque `breakpoint()`, donc il n'a pas de « dernière commande ».
- Remplacer par : « C'est pratique après `n`. Après `c`, méfie-toi : Entrée peut te faire sauter un arrêt. Tape plutôt la commande en entier. » Ici, « peut » est exact, car cela dépend de la version et du lancement.

**I2. Lignes 112, 116 et 263 : des « peut » et des « si » à remplacer par ce qui a été vu.** En ligne 112, le numéro de ligne change aussi, pas seulement `->`. Awa a 3.12 : son écran contredit le bloc dès le premier exemple.
- Ligne 112 : « Avec Python 3.12, la version d'Ubuntu 24.04, tu lis `cash.py(22)` et `-> cash = cash + change` : pdb s'arrête une ligne plus loin[^python-pdb]. Les valeurs sont les mêmes. »
- Ligne 116 : « Tape `q` pour quitter. Python 3.12 affiche alors un traceback qui finit par `bdb.BdbQuit` : c'est normal, tu as coupé le programme. Python 3.14 demande d'abord `Quit anyway? [y/n]` : réponds `y`[^python-pdb]. »
- Ligne 263 : « Tape `q`. Python 3.12 recharge alors le programme et `(Pdb)` revient : tape encore `q`. Python 3.14 sort tout de suite. »
- Solution du mini-exercice 2 (ligne 394), à ajouter : « Avec Python 3.12, la ligne montrée est `for note in NOTES:`. »
- Dans `sources.yaml`, compléter f20 avec la suite de la citation, qui prouve la phrase sur `BdbQuit` : « After the confirmation, the debugger will call sys.exit() immediately, instead of raising bdb.BdbQuit in the next trace event. »
- Journal : retirer le doute « Python 3.12 n'est pas installé ici ».

**I3. Lignes 327-331 : la commande `PYTHONBREAKPOINT=0 python cash.py` plante si Awa la tape.**
- Preuve : depuis l'exemple 3, `LINES` contient `envoi;300`. Rejoué en 3.12 et 3.14 avec une liste contenant `envoi;300` : `ValueError: montant hors limites : 300 FCFA`, code 1. La variable marche pourtant : avec la liste de départ et un `breakpoint()`, la sortie est `48220 FCFA` sans arrêt.
- Correction la plus sûre, à la fin de l'exemple 3 (ligne 263) : « Ibrahim vérifie : c'était 3 000. Dans `LINES`, remplace `envoi;300` par `envoi;3000`. »

**I4. Lignes 5, 146, 295 et 297-301 : une règle posée trop tard, et que l'histoire contredit (défaut 34).**
- Mireille se connecte au serveur, modifie `cash.py` (exemple 1) et le met en pause. La leçon dit ensuite « mieux vaut ne pas toucher au fichier », puis tout à la fin « ne fais jamais cela sur le programme que les clients utilisent ».
- Correction : poser la règle dès le début. Après la ligne 5, ajouter : « Elle travaille sur une copie du programme, jamais sur celui du guichet : un programme en pause ne sert plus personne. »
- Ligne 146 : « Tu peux aussi laisser le fichier intact : aucun `breakpoint()` à retirer ensuite. »
- Garder l'encadré `<Attention>` en rappel court, ou le remonter avant l'exemple 1.

**I5. Lignes 259 et 358 : « l'endroit où tu es se trouve en bas, marqué par `>` » n'est vrai qu'avant un `u`.**
- Preuve : après deux `u`, `w` affiche `>` devant `cash.py(20)closing_cash()`, avec deux étages en dessous (3.12 et 3.14). La doc dit seulement que l'appel le plus récent est en bas.
- Ligne 259 : « `w` affiche la pile d'appels, comme un traceback : l'appel le plus récent est en bas. Le `>` marque l'endroit où tu es. Il remonte avec toi quand tu tapes `u`. »
- Ligne 358 : « `w`. L'appel le plus récent est en bas, et `>` marque la fonction où tu es. »

**I6. Ligne 114 : « `print` ne l'aurait pas montrée » est trop fort et contredit la leçon 3.1.**
- Preuve : `print(f"{kind=}")`, l'outil de la leçon 3.1, affiche `kind='envoi '`. Et `print(n, kind, amount, change)` affiche `3 envoi  10000 -10000`, avec un double espace visible.
- Remplacer par : « Un simple `print(kind)` ne l'aurait pas montrée, car il affiche le texte sans guillemets. `p`, comme `f"{kind=}"` en leçon 3.1, les garde. »

## Mineur

- **M1. Ligne 315 : « La nuit, sans personne au clavier, il est interrompu ».**
  - La cause est l'absence de clavier **relié**, pas l'absence d'une personne.
  - Preuve : avec `</dev/null`, code 1 et pas de total dans les deux versions (`BdbQuit` en 3.12). Avec une entrée restée ouverte et muette, le programme attend encore.
  - Texte : « Lancé la nuit sans clavier relié, il est interrompu : le total n'est jamais affiché. Dans un terminal resté ouvert, il attend sans fin. »
- **M2. Ligne 325 : « il n'en reste aucun ».** `grep` cherche ce texte exact et rate `pdb.set_trace()`. La leçon 3.1 pose déjà cette nuance. Texte : « Si rien ne s'affiche, il ne reste aucun arrêt écrit de cette façon. »
- **M3. Ligne 112 : la leçon ne dit pas que la ligne `->` n'est pas encore exécutée.** Cela n'apparaît que dans la solution du mini-exercice 1. Ajouter : « Comme en leçon 3.2, une ligne montrée après `n` ou `b` n'est pas encore exécutée. »
- **M4. Ligne 163 : `--Call--` et l'arrêt sur `def` ne sont pas expliqués**, alors qu'il faut deux `n`. Texte pour la ligne 186 : « `--Call--` annonce que tu entres dans une fonction. Le premier `n` quitte la ligne `def`, le second va au test. »
- **M5. Ligne 122 : la règle « avant chaque `p`, dis-toi la valeur que tu attends » n'est suivie ni dans l'exemple 3 ni avec pytest.** Ajouter avant `p kind` : « Tu attends `'envoi'`. » Sinon, limiter la règle : « Quand tu cherches un résultat faux, … ».
- **M6. Ligne 42 : « Recopie-le exactement, espaces compris » donne l'indice du bug.** Les règles communes (n° 7) demandent de ne pas dire où il est. Texte : « Copie-le et colle-le sans rien changer. »
- **M7. Ligne 293 : la commande manque.** Texte : « … dans `closing_cash`, enregistre et relance `python -m pytest` : `1 passed`. » Dire aussi que `q` arrête toute la série de tests (`Quitting debugger`) et que `c` passe à la suite. Je n'ai pas joué `c` avec plusieurs échecs.
- **M8. Ligne 339 : `cash.py` a changé depuis.** Texte : « Le programme est arrêté sur cette ligne de la **première** version de `cash.py` ». Pour la question 3 (ligne 350), il n'y a pas de variable `c` : « voir une variable nommée `c`, s'il y en avait une ».
- **M9. Ligne 126 et f4 : la source dit « Most commands… one or two letters ».** Texte : « Pour celles-ci, une lettre suffit : ».
- **M10. Schéma `fabrication/00-fondations/03-qualite/03-deboguer/pdb/assets/pdb-schema.svg`.**
  - Il est juste, lisible et accordé au texte (lignes 20 et 21 vérifiées).
  - Sur fond sombre, les lettres `n`, `s` et `c` (`#334155`, hors des cadres) sont presque invisibles. La plateforme met un fond blanc, mais pas GitHub ni VS Code en thème sombre.
  - Passer ces trois lettres en `#64748b`, comme les flèches.
- **M11. Couleur en 3.14.** Le journal dit que pdb peut colorer le code, et la leçon n'en parle pas. Une demi-phrase suffit : « En 3.14, le code peut être en couleur. »

## Vérifié et correct

- **Citations** : les 23 sont présentes mot pour mot dans les pages 3.14 et pytest 9.0.x.
- **Calculs** : 48 220, 68 330, 10 110 et 60 110 ; 5 puis 4 billets ; restes 7 500, 2 500 et 1 500.
- **`b 20, n == 3`** : bonne ligne, et arrêt au troisième tour seulement. Les lignes 22, 28 et 14 après correction sont justes.
- **Post-mortem sur un `assert` faux** : `p kind` donne `NameError`, donc la limite annoncée ligne 295 est réelle. Le `breakpoint()` sous pytest fonctionne.
- **`PYTHONBREAKPOINT=0`** : sans arrêt dans les deux versions, y compris sous pytest.
- **Longueur** : 1 552 mots avec le comptage de `contenu.py`. Il reste environ 350 mots pour les ajouts. Aucune phrase de plus de 20 mots, aucun piège MDX.
- **`sources.py`** : 0 bloquant, 10 alertes. Celles que j'ai lues sont de faux positifs, sur des phrases de relevé ou d'énoncé.
- **`contenu.py` sur la leçon seule** : ses 17 bloquants viennent du front matter et des sections de chapitre, donc sans objet avant assemblage.
- **Glossaire** : `pdb`, `post-mortem`, `débogueur` et `point d'arrêt` y sont maintenant, en bonne catégorie. `tableau-faits.md` est antérieur à cet ajout.
- **Répétitions avec 3.1 et 3.2** : acceptables. « Prédire la valeur » et « `grep` avant le commit » reviennent, avec un autre outil. Un « comme en leçon 3.2 » en ligne 122 suffirait.
- **Prérequis** : `ssh`, `grep -rn`, `enumerate` et les variables d'environnement apparaissent déjà dans les modules 0.1 et 0.2.
- **Licences, secrets, données personnelles** : rien à signaler.

## Non vérifié

- Ubuntu ou WSL réels, et un vrai serveur par `ssh` : tout a été joué sous macOS. Le Python 3.12.16 testé n'est pas le paquet d'Ubuntu.
- Python 3.11 et 3.13 : non rejoués. Pour 3.13, j'ai lu le relevé 13 de l'auteur.
- L'affichage en couleur de 3.14 : essais faits avec `NO_COLOR=1`.
- Un lancement réel par `cron` ou `systemd` : simulé avec `</dev/null`.
- Le rendu dans la plateforme : j'ai lu le composant d'image et regardé le SVG sur fond clair et sombre, sans lancer le site.
- La doc française de pdb, et la page 3.12 citée au journal.
