**Relecture élève (Awa) du chapitre 3 « Déboguer » et des exercices 11, 12 et 13**

**Verdict.** Je n'ai rencontré aucun blocage bloquant. Tout le code du terminal marche comme annoncé et les trois exercices sont passés. Il reste un point important, qui ne joue que si une panne précise survient, et quelques gênes mineures.

Fichier relu : `00-fondations/03-qualite/cours/03-deboguer.mdx`

**Deux limites de ma relecture**
- J'ai lu le fichier d'un seul bloc, donc les solutions des mini-exercices étaient visibles avant que je réponde. Je ne peux pas dire que je les ai réussis à l'aveugle. J'ai seulement vérifié que la leçon suffit et que les solutions sont justes.
- Pour ce qu'Awa connaît déjà, j'ai cherché les notions dans les cours précédents (grep), sans relire ces cours en entier.

## Blocages classés

**Bloquant** : aucun.

**Important**
- **Ligne 776, leçon 3.2, erreur « Le test ne démarre pas, ou ne s'arrête pas ».** « avec le même moteur […] la doc propose l'option `--no-cov`, dans le réglage `python.testing.pytestArgs` ».
  - Awa ne sait pas ce qu'est « le même moteur ». Elle ne sait pas non plus écrire ce réglage dans `settings.json`, où il faut ajouter une virgule à la ligne précédente. Je n'ai pas pu vérifier si le symptôme survient chez elle.
  - Correction : montrer la ligne `"python.testing.pytestArgs": ["--no-cov"]`, dire d'ajouter la virgule, et supprimer ou expliquer « moteur ».

**Mineur**
- **Ligne 253, leçon 3.1.** « Un cours du MIT parle de TypeScript, un autre langage. Pour lui, le code d'une bibliothèque est sans doute plus fiable que le tien. »
  - J'ai relu deux fois : qui est « lui » ? « MIT » n'est pas expliqué, et TypeScript ne m'apprend rien.
  - Proposition : « Une bibliothèque très utilisée est sans doute plus fiable que ton code : soupçonne d'abord le tien. » La note de bas de page suffit pour la source.
- **Ligne 183, leçon 3.1.** « Avec Python 3.12 […] tu vois seulement des `^`. »
  - On comprend seulement après comparaison. Proposition : « tu vois des `^` à la place des `~` ».
- **Ligne 717, leçon 3.2.** « la section BREAKPOINTS […] permet de le faire ».
  - Le geste n'est pas dit (survol puis croix, ou case à décocher).
- **Lignes 727 à 742, leçon 3.2, « Déboguer un test ».** « La pause arrive sur ton point d'arrêt ».
  - La leçon ne dit pas de garder le point d'arrêt conditionnel de la ligne 13. Si Awa l'a retiré, le test ne s'arrête pas. Ajouter « Garde le point d'arrêt de la ligne 13 ».
- **Ligne 1540, leçon 3.4.** « la fixture `caplog` de pytest donne accès aux logs ».
  - Phrase jamais utilisée ensuite : elle ne m'apprend rien. La supprimer, ou donner trois lignes d'exemple.
- **Exercice 12, ENONCE, « Attention au signe `%` ».**
  - L'explication est claire pour le cas décrit, mais sans exemple. Sans `%s` dans le message, `%%` s'écrit tel quel (vérifié : `niveau sous 20 %%`).
  - Un `%` oublié peut donner `ValueError: incomplete format`, que la leçon 3.4 ne cite pas (lignes 1563 à 1566). L'indice « ne peut pas être assemblé » le rattrape.
  - Proposition : un exemple hors sujet, `logger.info("%s : remise de 10 %%", "T-1")`.
- **Exercice 13, `starter/test_shop.py` ligne 19.** « Naivo et le tirage du jour ».
  - L'énoncé parle de la plus grosse recharge, pas d'un tirage au sort. Écrire « le gagnant du jour ».
- **Exercice 13, indice 3, plainte 3.** « comme dans un dictionnaire ».
  - Pour Awa, « dictionnaire » désigne maintenant le `dict` de Python. Écrire « comme les mots d'un dictionnaire de français ».

## Sorties comparées

Aucune différence inattendue avec Python 3.14. Seuls changent les chemins, les dates, les heures et le chemin de `statistics.py`, ce que le cours annonce.

Avec Python 3.12, le cours prévient bien de tout ce que j'ai observé :
- les repères `^` du traceback et des logs ;
- pdb arrêté une ligne plus loin après `breakpoint()` ;
- `bdb.BdbQuit` après `q` ;
- le rechargement après le post-mortem.

Ce qui est confirmé en le faisant :
- **3.1** : les trois exemples, l'erreur de la correction « là où ça casse » et le `grep`.
- **3.3** : les trois exemples, `--pdb`, `PYTHONBREAKPOINT=0`, le lancement sans clavier et le comportement d'Entrée après `c`.
- **3.4** : les niveaux, `night.log`, `chmod`, les deux erreurs et le chemin avec `~`.
- **3.5** : toutes les sorties et les tests rouges puis verts.

## Mini-exercices (exécutés, solutions justes)

| Mini-exercice | Résultat |
| --- | --- |
| trace-erreur-1 et 2 | sorties conformes (`AGENCE MAROUA`, `335`) |
| debogueur-1 | valeurs vérifiées à la main, pas dans VS Code |
| debogueur-2 | `7000` confirmé ; tableau des pauses vérifié à la main |
| pdb-1 | réponses cohérentes avec les commandes essayées |
| pdb-2 | restes conformes en 3.14 et 3.12, puis `4 billets` |
| logging-1 | niveaux déductibles du tableau de la leçon |
| logging-2 | `refunds.log` conforme, sans PIN |
| methode-debogage-1 | les trois règles sont bien dans la leçon |
| methode-debogage-2 | `4`, puis `3` après correction |

## Exercices

Je n'ai jamais ouvert `solution/`, ni le code des tests. J'ai ouvert les `indices.md` seulement après avoir réussi : aucun indice utilisé. Une réussite sans aide de ma part ne garantit pas celle d'une vraie débutante.

- **11 : réussi**, les 6 contrôles au vert.
  - Panne 2 lue avec pdb (12 enfants), panne 3 avec un `print` (`len(paid)=8`).
  - Les messages du contrôle arrivent un par un et disent quoi faire. Aucun blocage.
- **12 : réussi au premier essai**, avec 3.14 ; le programme donne aussi 432 m3 avec 3.12.
  - Essais `DEBUG` et fichier absent conformes.
  - Le tableau des événements suffit pour choisir les niveaux, avec la leçon 3.4. Les deux questions seules ne séparent pas `ERROR` de `CRITICAL`, mais le tableau de la leçon (ligne 1310, « le fichier du jour est introuvable ») et la colonne « Pour t'aider à choisir » lèvent le doute.
- **13 : réussi**, 3 tests écrits puis rouges, tous les contrôles au vert après correction.
  - Les messages `TON CODE` étaient compréhensibles.
  - J'ai trouvé les causes en lisant le code, sans remplir le carnet ni faire d'expérience.

## Objectif O3

Je sais remonter d'un traceback ou d'un résultat faux à la cause, utiliser pdb et `logging`, et garder un test. La partie « arrêter le programme avec le débogueur de VS Code » n'est pas vérifiée de mon côté ; pdb couvre l'arrêt du programme.

## Non essayé
- **VS Code (leçon 3.2)** : aucun clic. Sont non vérifiés la barre d'état, `Python: Select Interpreter`, les touches, le point d'arrêt conditionnel et « Debug Test ». À la lecture, les gestes se suivent seul, sauf les deux points signalés (lignes 717 et 727 à 742). Le code Python de la leçon donne bien `50`, `347`, `1932`, puis `5012`.
- **Environnement** : ni Windows ni WSL (essais sur macOS), ni cron, ni `ssh`.
- **Contrôles des exercices** : `check.py` lancé sur une copie réduite dans le scratchpad, pas depuis le dépôt.
- **Images et liens** : les schémas SVG n'ont pas été regardés, les liens des sources n'ont pas été ouverts (pas d'internet).

Dépôt non modifié, rien de commité. Mes essais sont dans `/private/tmp/claude-501/s/905996829603/scratchpad/awa-ch3/`.
