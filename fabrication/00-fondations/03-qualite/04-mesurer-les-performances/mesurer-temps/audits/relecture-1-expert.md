# Relecture expert : leçon 4.1 `mesurer-temps` (27 décembre 2026)

Fichier relu : `fabrication/00-fondations/03-qualite/04-mesurer-les-performances/mesurer-temps/lecon.mdx`. Je n'ai modifié aucun fichier du dépôt.

**Verdict : aucun bloquant, 5 importants, 7 mineurs.** Le code, les sorties et les conclusions chiffrées tiennent. Les remplacements ajoutent moins de 100 mots : la leçon reste sous 1 850.

## Bloquant

Aucun.

## Important

**I1. Lignes 155-156 et 373 : `user` et `sys` de Bash sont prouvés par la page d'un autre programme.**
- Texte : « `sys` est le temps que le processeur passe […] dans le noyau du système : sa partie centrale[^man-time] ».
- Preuve : `time(1)` décrit GNU time (`/usr/bin/time`, formats `%U` et `%S`), pas le mot `time` de Bash. Le doute est au journal, pas dans la leçon. **Le sens est juste.** La doc de Bash dit la même chose, sauf le mot « noyau » :
  - Manuel de Bash, « Bash Variables », entrée `TIMEFORMAT` : `%U` « The number of CPU seconds spent in user mode. », `%S` « The number of CPU seconds spent in system mode. »
  - Même page, format par défaut : `$'\nreal\t%3lR\nuser\t%3lU\nsys\t%3lS'`. C'est exactement la sortie montrée, ligne vide et tabulations comprises.
  - Pour le noyau, `times(2)` : « the CPU time spent executing instructions of the calling process » et « the CPU time spent executing inside the kernel while performing tasks on behalf of the calling process ».
- À faire : lire ces deux pages avec `lire_page.py`, remplacer la source `man-time` et les faits f3 et f4, puis corriger la table du journal. Licence du manuel de Bash : GNU FDL. Celle de `times(2)` est à relever.
- Remplacement :
```
- `user` est le temps pendant lequel le processeur exécute le code du programme lui-même[^bash-variables] ;
- `sys` est le temps que le processeur passe, pour ce programme, dans le noyau du système : sa partie centrale[^man-times].
```
```
[^bash-variables]: Free Software Foundation, [« Bash Variables (Bash Reference Manual) »](https://www.gnu.org/software/bash/manual/html_node/Bash-Variables.html) (anglais), entrée `TIMEFORMAT`, consultée le 27 décembre 2026.
[^man-times]: Linux man-pages project, [« times(2) — Linux manual page »](https://man7.org/linux/man-pages/man2/times.2.html) (anglais), consultée le 27 décembre 2026.
```

**I2. Ligne 239 : conseil risqué.**
- Texte : « **les autres programmes** : navigateur, mise à jour, antivirus. Ferme ce que tu peux ; »
- Preuve : lu tel quel, il invite à couper l'antivirus ou à interrompre une mise à jour (`redaction.md`, défaut 6).
- Remplacement :
```
- **les autres programmes** : ferme le navigateur, par exemple. Ne coupe jamais l'antivirus ni une mise à jour : attends qu'ils aient fini ;
```

**I3. Ligne 240 : le renvoi ne prouve pas la phrase.**
- Texte : « **le premier lancement** : des données peuvent ne pas être encore dans la mémoire rapide du PC[^algorithmica-noise]. Ne garde pas ce lancement s'il est à part ; »
- Preuve : la page parle du cache du processeur au début d'une mesure, **dans un même programme**. Son remède est une boucle d'échauffement avant le chronomètre. Elle ne dit rien du premier lancement d'un programme. L'auteur ne l'a pas observé non plus (`07-premiers-lancements.txt` : 0,800, 0,835, 0,790 et 0,882 s). « Mémoire rapide » peut aussi être pris pour la RAM, et « à part » est flou.
- Remplacement, en déduction et sans renvoi (retirer f16, ou le noter « non utilisé ») :
```
- **le premier lancement** : Python et tes fichiers sont peut-être encore à lire sur le disque. S'il est bien plus long que les suivants, ne le garde pas ;
```

**I4. Lignes 3, 7 et 289-296 : l'histoire se contredit et Mireille n'a pas de verdict.**
- Textes : « le résultat se fait attendre », « La correction viendra en leçon 4.2. », « Un bilan, une fois par soir | moins de 10 s | But atteint : ne change rien ».
- Preuve : le cas de Mireille (« Chaque soir ») est la première ligne du tableau, donc il ne faut rien changer. Pourtant, la ligne 7 annonce déjà la correction. Le `real` mesuré est de 0,67 s : ce contraste est une bonne leçon, mais il n'est jamais dit. Awa ne saura pas pourquoi la 4.2 corrige.
- Remplacements :
  - Ligne 7 :
```
Tu vas mesurer les deux, puis décider s'il faut vraiment accélérer.
```
  - Ligne 296 :
```
Le programme et les mesures sont les mêmes. Seul le besoin change la décision. Pour le bilan du soir de Mireille, 0,67 s suffit largement : « c'est lent » était une impression. Mais le guichet veut maintenant un bilan après chaque transfert. C'est pour ce second besoin que la leçon 4.2 corrigera l'étape lente.
```
- Note pour la 4.2 : elle renvoie au « but fixé », mais compare des `real` (0,43 s avec l'ensemble), alors que le but de 0,1 s porte sur les quatre étapes. À harmoniser là-bas.

**I5. Ligne 235 : l'ordre des relevés est inversé.**
- Texte : « Pendant nos relevés, d'autres programmes se sont mis à travailler sur le même PC. Le `real` du bilan est alors monté de 0,67 s à 5,35 s. »
- Preuve : les 5,347 s viennent de `02-passe.txt` (16 h 21), les 0,665 s de `06-passe.txt` (16 h 30). La durée n'est donc pas « montée » de l'une à l'autre.
- Remplacement :
```
L'écart peut être bien plus grand. Pendant nos relevés, d'autres programmes travaillaient sur le même PC, plus ou moins selon le moment. Le `real` du bilan a varié de 0,67 s à 5,35 s. Le code, lui, n'avait pas changé.
```

## Mineur

**M1. Lignes 300-304 : le symptôme peut être différent chez Awa.**
- Texte : « Ma durée vaut des milliers de secondes ».
- Preuve : sous Linux, `perf_counter` de Python 3.12 lit l'horloge monotone du système (`Python/pytime.c`, branche 3.12), qui part en pratique du démarrage. Un Ubuntu (WSL) lancé depuis deux minutes afficherait environ 120 s.
- Remplacement du titre : `<Erreur titre="Ma durée est beaucoup trop grande">`
- Remplacement de la cause :
```
**Cause :** tu as affiché `perf_counter()` seul. Cette valeur part d'un point inconnu : chez toi, le nombre sera différent, peut-être plus petit.
```

**M2. Lignes 164-165 : il manque le cas `user` + `sys` plus grand que `real`.**
- Preuve : quatre processus lancés avec Python 3.12 donnent `real` 10,6 s et `user` 27,8 s.
- À ajouter après la ligne 165 :
```
Un programme qui utilise plusieurs cœurs peut même afficher `user` + `sys` plus grand que `real` : les temps des cœurs s'additionnent.
```

**M3. Ligne 152 : « Dans Bash, le terminal d'Ubuntu ».**
- Preuve : le glossaire dit « bash : le shell d'Ubuntu » et distingue shell et terminal.
- Remplacement : `Dans Bash, le shell d'Ubuntu,`

**M4. Ligne 177 : la preuve ne couvre pas Python 3.12.**
- Texte : « Dans le Python que tu utilises, `perf_counter` ne peut pas reculer[^python-time]. »
- Preuve : la page 3.14 le dit pour CPython et précise « Changed in version 3.13: Use the same clock as time.monotonic() ». La page 3.12 n'en dit rien pour `perf_counter`. Le fait reste **vrai** en 3.12 hors Windows : `_PyTime_GetPerfCounter` y appelle `py_get_monotonic_clock`.
- Correction : garder la phrase et compléter la note :
```
La page décrit Python 3.14 ; en 3.12, sous Linux et macOS, `perf_counter` lit aussi une horloge qui ne recule pas.
```

**M5. Ligne 244 : « pas de ton code ».**
- Preuve : la source dit « not caused by variability in Python's speed ».
- Remplacement :
```
Les valeurs hautes viennent en général des autres programmes, pas de Python lui-même[^python-timeit].
```

**M6. Ligne 237 : « ce qui fausse le plus souvent une mesure » n'est pas sourcé.**
- Remplacement : `Voici quatre choses qui faussent une mesure :`

**M7. Glossaire.**
- « temps écoulé » et « temps processeur » sont proposés au journal, mais absents de `docs/glossaire.md` : à ajouter avec la leçon.
- « regex » est en catégorie A. Ligne 5, une incise suffit pour rappeler le mot du 0.1 : « Une expression régulière (*regex*), relancée 10 000 fois ! »
- Les autres termes en gras signalés par le tableau sont des mises en relief, pas des termes.

## Confirmé

- **Citations** : les 16 (f1 à f16) se trouvent mot pour mot dans les pages gardées. À part I1, I3, M4 et M5, les phrases ne dépassent pas leur source.
- **Licences** : pages « pando » en CC BY 4.0, Algorithmica « Copyright 2021–2022 Sergey Slotin » (résumé seulement, note C++ présente).
- **Code rejoué** dans un dossier neuf, en 3.12 et 3.14 :
  - `transfers.csv` fait 227 819 octets, identique dans les deux versions, et le bilan est le même au caractère près.
  - `ruff` (règles E, F, W) ne signale rien.
- **Rapports entre mesures** (PC chargé) :

| Mesure | Leçon | Mes relevés |
| --- | --- | --- |
| Part des clients | 92 % | 89 à 94 % |
| 8 000 contre 1 000 lignes, `count_clients` | 31 fois | 26 à 35 fois |
| Chaque doublement, `count_clients` | plus que doubler | 2,5 à 3,4 fois |
| Chaque doublement, `total_fees` | environ double | environ 2 fois |

- **« Gênante avec le fichier d'un mois »** : juste. 300 000 lignes prennent environ 32 fois plus de temps que 10 000. À partir des 0,44 s de la leçon, cela ferait environ 14 s, au-dessus du but de 10 s.
- **Erreur 2** (`start` lu une seule fois) : reproduite, les durées montent et « Frais » dépasse « Lecture ».
- **`time sleep 2`** : `real` 2,18 s, `user` et `sys` presque nuls.
- **zsh sur Mac** : une seule ligne, `total` à la fin.
- **Calculs** : 0,72 s, 7,8 s, 0,4 s et 0,03 s sont exacts. Les buts sont dits inventés.
- **« Garder la plus petite durée »** : bien justifié. **`perf_counter` contre `time.time`** : juste.
- **Périmètre** : pas de `cProfile`, de `timeit` utilisé, de mémoire, de notation O ni d'explication sur les ensembles. Les renvois vers 4.2, 4.4 et le chapitre 6 tiennent en une phrase.
- **Format** :
  - `contenu.py` ne signale que l'absence de front matter et des sections de chapitre, plus « 2 `<Erreur>` au lieu de 3 ». C'est normal pour une leçon non assemblée.
  - Aucun code en ligne ne dépasse 30 caractères.
  - Aucune phrase ne dépasse nettement 20 mots. Les quelques-unes à 21 ou 22 tiennent à la ponctuation et aux symboles comptés.
- **Schéma** regardé en image : lisible, barres proportionnelles, mêmes noms et même ordre que le texte, étape lente signalée par le texte et pas seulement par la couleur.

## Non vérifié

- Bash sous Ubuntu 24.04 ou WSL : aucune machine Linux ici, essais faits avec le Bash 3.2 de macOS. La présentation attendue vient du format par défaut du manuel, et le `man bash` d'Ubuntu 24.04 confirme le sens de `time`.
- Un Ubuntu réglé en français affiche peut-être une virgule (`0m0,665s`). Je n'ai trouvé ni source ni moyen de l'essayer : ne pas l'écrire sans relevé.
- Durées sur un Core i3.
- Horloge système reculée pendant une mesure : seulement d'après la doc.
- Rendu dans la plateforme (compilation MDX, affichage à 360 px) : non lancé.

Mes essais sont dans `/private/tmp/claude-501/s/905996829603/scratchpad/expert-4-1/`.
