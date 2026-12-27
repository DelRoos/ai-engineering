# Journal du QCM du chapitre 3 (0.3)

Écrit le 27 décembre 2026. 15 questions, `0.3-q37` à `0.3-q51`, trois par leçon. Objectif : O3. Relu par un expert le même jour (voir « Corrections »).

## Relevés

Deux versions, sur un Mac : Python 3.14.8 et Python 3.12.16, avec pytest 9.0.3. Réglages : `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`. Un dossier `qNN` par question, dans le dossier temporaire `ch3/qcm/` (non gardé dans le dépôt). **La bonne réponse est la même dans les deux versions pour les 15 questions.**

Les programmes complets de q37, q40, q42, q45, q46, q47, q48 et q51 ont aussi été extraits du fichier YAML final, puis rejoués. q40, q41 et q42 ont été rejouées avec pdb et avec debugpy, le moteur de débogage de VS Code, mais pas dans la fenêtre de VS Code.

Écarts entre les relevés et ce que montre le QCM :

- les dossiers sont adaptés à Ubuntu (`/home/…`, `/usr/lib/python3.14/`), comme dans le cours ;
- pdb lit ses commandes depuis un fichier : elles ont été replacées après chaque `(Pdb)` par un script ;
- q43 et q45 montrent un extrait de la session ; dans q44, `…` remplace les lignes entre l'échec et l'ouverture de pdb ;
- q41 montre les noms donnés par debugpy, un par ligne, dans l'ordre de CALL STACK ;
- q39, q41, q43, q44 : le corps des fonctions n'est pas montré. q46 : l'import et la ligne du logger ne sont pas montrés.

## Preuves

| Question | Leçon (`notion`) | Piège testé | Phrase du cours | Relevé |
| --- | --- | --- | --- | --- |
| 0.3-q37 | 3.1 `trace-erreur` | Corriger là où ça casse | « elle reçoit une valeur juste et rend une valeur mauvaise : le bug est chez elle » | `ZeroDivisionError` dans `share` ; avec `not in` : `30000 FCFA` |
| 0.3-q38 | 3.1 `trace-erreur` | Partir de la bibliothèque, ou du haut | « arrête-toi à la première frame **de ton dossier** que tu rencontres » | 4 frames ; `random.py` : ligne 353 en 3.14, 347 en 3.12 |
| 0.3-q39 | 3.1 `trace-erreur` | Accuser la fonction qui rend la valeur fausse, sans contrôler son entrée | « la valeur y est juste : le bug est **après**. » | `net=[60, 62, 58]`, `price=174000` ; le bug est dans `add_weights` |
| 0.3-q40 | 3.2 `debogueur` | Prendre une ancienne valeur pour un bug | « La ligne surlignée n'est pas encore exécutée » ; « c'est le reste du tour précédent » | 2e pause : 30, 50, 80, 10 ; après `F10` : `gap` 30 |
| 0.3-q41 | 3.2 `debogueur` | Lire CALL STACK comme un traceback | « `compute_fee` est en cours. `total_fees` attend sa réponse » | pile identique ; dans `delivery_price`, `kilos` vaut 300 |
| 0.3-q42 | 3.2 `debogueur` | Croire que le tour en cours compte déjà dans `total` | « ne met en pause que si une condition est vraie » | première pause : `crates` 8, `total` 2100 |
| 0.3-q43 | 3.3 `pdb` | Relancer `n` au lieu d'entrer | « exécute la ligne, mais s'arrête dans la fonction appelée » | a : entre, `price` 1000 puis 1030. b : 1030. c : programme fini. d : `NameError` |
| 0.3-q44 | 3.3 `pdb` | Croire que le post-mortem garde une fonction finie | « la fonction testée a déjà rendu son résultat, et ses variables n'existent plus » | a : pytest, `NameError`. b : pdb se ferme. c : `NameError`. d : `rest` vaut 100 |
| 0.3-q45 | 3.3 `pdb` | Confondre deux variables de même nom | « Chaque `u` remonte d'un étage. » | `-15`, puis `25` |
| 0.3-q46 | 3.4 `logging` | Croire que le fichier est remplacé, ou oublier le seuil | « par défaut, chaque lancement écrit **à la suite** » ; « Avec `logging.WARNING`, il n'y aurait ni début, ni fin. » | 3 lignes, puis 4 |
| 0.3-q47 | 3.4 `logging` | Oublier que le traceback montre la valeur | « écris `logger.error` avec un message à toi, sans la valeur ni `logger.exception` » | numéro écrit : a et b toujours, d en `DEBUG` (rien en `INFO`), c jamais |
| 0.3-q48 | 3.4 `logging` | Changer le second réglage, qui est ignoré | « le premier réglage gagne et les suivants sont ignorés » | départ : ni fichier, ni écran. a : 3 lignes. b : pas de fichier. c : fichier vide. d : à l'écran |
| 0.3-q49 | 3.5 `methode-debogage` | Garder une hypothèse qui explique un seul essai | « une explication possible, en accord avec tous les faits » | tableau affiché par le programme, qui fait `sum(set(sales))` |
| 0.3-q50 | 3.5 `methode-debogage` | Choisir un essai qui ne peut rien rejeter | « demande une analyse qui peut lui donner tort » | H1 / H2 : a 20/20, b 5/10, c 10/10, d 15/15 |
| 0.3-q51 | 3.5 `methode-debogage` | Accepter une correction de façade | « Si ta modification ne touche pas ce qui suit « parce que », elle cache le symptôme. » | a -22 au lieu de -17 ; b -16, c 4, d -19 : justes |

## Questions liées à une commande ou à une sortie précise

À revoir si la leçon change :

- 3.1 : q38 (forme du traceback, chemin de la bibliothèque), q39 (écriture `{…=}`).
- 3.2 : q40 (`F10`, `F5`, VARIABLES), q41 (ordre de CALL STACK), q42 (`F5`, point d'arrêt conditionnel).
- 3.3 : q43 (`s`, `n`, `c`, `l`, `u`), q44 (`--pdb`, `breakpoint()`), q45 (`-c continue`, `u`).
- 3.4 : q46 (ajout à la suite, seuils), q47 (`logger.exception`), q48 (premier `basicConfig`).

q37, q49, q50 et q51 dépendent surtout d'une idée. Le texte de la `ZeroDivisionError` change entre 3.12 et 3.14 : q37 ne le montre pas.

## Points à faire juger par l'expert

- q37 : même idée que `trace-erreur-1` (fonction coupable déjà finie). Le code, l'erreur et la question sont différents.
- q42 : proche de `debogueur-1`, avec une condition en plus. La remise ressemble à celle de l'exemple 3 de la leçon 3.2.
- q45 : l'exemple 3 de la leçon 3.3 utilise aussi `u`. Ici, le piège est le nom commun aux deux fonctions.
- q51 : on peut répondre en lisant le code, sans penser à la méthode.

## Équilibre

Bonne réponse : a 4, b 4, c 4, d 3. Longueur (égalités comprises) : la plus longue 4 fois, la plus courte 4 fois. Niveaux : 1 × 3, 2 × 8, 3 × 4.

## Contrôle

`outils/qcm.py … --valider` : 0 bloquant, 0 alerte.

## Corrections après la relecture expert (27 décembre 2026)

Rapport : `relecture-expert-qcm.md` ; 0 bloquant, 2 importants, 5 mineurs. Tout est appliqué par l'intégrateur. Les doutes ci-dessus sur q42 et q51 concernent la première version.

| Question | Correction |
| --- | --- |
| q42 | Réécrite : la condition porte sur `total`, on cherche le tour. L'ancienne était trop proche de `debogueur-1` |
| q45 | Numéro de ligne 10 au lieu de 13 dans la sortie ; explication du choix d |
| q47 | Réécrite : `KeyError` et numéro de téléphone, au lieu de `int` et code secret, déjà dans la leçon |
| q40 | Choix d : « arrêter et relancer », car `F5` ne relance pas pendant une pause |
| q50 | L'essai doit rejeter une hypothèse quel que soit le résultat |
| q51 | Réécrite : trouver l'essai qui prouve que le bug est caché |

q42, q45, q47 et q51 ont été extraites du YAML final et rejouées avec Python 3.14.8 et 3.12.16 : mêmes réponses.
