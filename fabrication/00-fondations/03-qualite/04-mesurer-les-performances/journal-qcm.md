# Journal du QCM du chapitre 4 (0.3)

Écrit le 27 décembre 2026. 15 questions, `0.3-q52` à `0.3-q66`, trois par leçon. Objectif : O5. Pas encore relu par un expert.

## Relevés

Deux versions, sur un Mac : Python 3.14.8 et Python 3.12.16, avec `PYTHONDONTWRITEBYTECODE=1`. Un dossier `qNN` par question, dans le dossier temporaire `ch4/qcm/` (non gardé dans le dépôt). **La bonne réponse est la même dans les deux versions pour les questions rejouées.** Les durées et le profil montrés viennent de Python 3.14.

Le PC était très chargé (charge de 15 à 20). Les durées sont de vrais relevés, mais elles varient jusqu'au double d'un passage à l'autre. Chaque bonne réponse tient à un rapport ou à un ordre de grandeur.

Le code de q52, q58, q60, q62, q64, q65 et q66 a été extrait du fichier YAML final, puis rejoué. Dans ce passage, les durées de q52, q62 et q66 étaient plus courtes que celles du QCM, avec la même réponse.

Écarts entre les relevés et ce que montre le QCM :

- q52 : le corps des trois fonctions n'est pas montré ;
- q53, q54, q61, q66 : les noms et la mise en page des lignes sont ajoutés autour des valeurs relevées ;
- q55, q56 : extraits du tableau de `cProfile`. Dans q56, la ligne de `lower`, appelée 180 000 fois, est retirée ;
- q57 : le code n'est pas montré. `real 0m0.886s` est la plus petite de trois durées. Dans Bash, une tabulation sépare les deux mots.

## Preuves

| Question | Leçon (`notion`) | Piège testé | Phrase du cours | Relevé (3.14 ; 3.12) |
| --- | --- | --- | --- | --- |
| 0.3-q52 | 4.1 `mesurer-temps` | Lire des durées cumulées comme des durées d'étape | « Chaque ligne contient donc aussi toutes les étapes d'avant. » | 0,01 / 2,06 / 2,34 s ; 0,01 / 1,42 / 1,67 s |
| 0.3-q53 | 4.1 `mesurer-temps` | Croire que l'étape la plus longue le restera | « Deux fonctions du même programme peuvent donc grandir très différemment. » | à 16 000 : étiquettes 8,7 s, doublons 19,5 s ; 3,2 s et 6,9 s |
| 0.3-q54 | 4.1 `mesurer-temps` | Accélérer beaucoup une petite étape | « Commence par l'étape la plus longue. » | 0,055 / 0,023 / 0,717 s ; 0,043 / 0,018 / 0,413 s |
| 0.3-q55 | 4.2 `profiler-code` | Compter tout le `cumtime` comme un gain possible | « le temps passé **dans la fonction elle-même** » | `plan_routes` 0,338 et 1,119 ; 0,449 et 1,810 |
| 0.3-q56 | 4.2 `profiler-code` | Ne pas voir la multiplication dans `ncalls` | « Un nombre d'appels surprenant peut signaler une erreur dans le code » | 90 000 appels dans les deux versions |
| 0.3-q57 | 4.2 `profiler-code` | Comparer un profil et un chronomètre | « n'annonce jamais « j'ai gagné tant » à partir d'un profil » | avant : profil 1,812 s, `real` 0,907 s ; après : `real` 0,886 s. En 3.12 : 1,944 s, 0,700 s, 0,704 s |
| 0.3-q58 | 4.3 `memoire-programme` | Additionner deux textes qui ne coexistent pas, ou oublier le record | « La mémoire actuelle retombe, mais le pic reste. » | 5 Mo, 8 Mo dans les deux versions |
| 0.3-q59 | 4.3 `memoire-programme` | Croire que toute lecture ligne par ligne a un pic stable | « `list` réclame toutes les lignes et les garde. `sorted` fait la même chose. » | 20 000 puis 100 000 lignes. Tri : 0,31 puis 1,20 Mo. Les trois autres : 0,15 deux fois. En 3.12 : 0,25 puis 1,20 ; 0,02 deux fois |
| 0.3-q60 | 4.3 `memoire-programme` | Prendre la photo trop tard | « Prends donc la photo au moment où la mémoire est pleine, avant la fin de la fonction. » | b : 5,9 Mo. a et d : `RuntimeError`. c : 0,0 Mo |
| 0.3-q61 | 4.4 `timeit` | Juger sur le rapport seul, ou se tromper d'unité | « Multiplie toujours le gain par le nombre d'appels. » | 5,54 et 1,14 usec ; 5,22 et 1,16 usec |
| 0.3-q62 | 4.4 `timeit` | Prendre la durée d'une série pour celle d'un appel | « tu prends toi-même le `min`, puis tu divises par le nombre de tours » | minimum 0,529 s ; 0,618 s |
| 0.3-q63 | 4.4 `timeit` | Accuser tout code qui modifie la liste, ou `sorted` | « le deuxième tour fait-il le même travail que le premier ? » | `clear` 133 nsec, contre 158 usec avec une copie. `reverse` 21,8 usec, `sum` 446 usec, `sorted` 4,92 msec |
| 0.3-q64 | 4.5 `optimiser-boucles` | Sortir la ligne trop loin, ou pas assez | « **sa valeur change-t-elle d'un tour à l'autre ?** » | lectures : départ 2 000, b 4, c 500. a et d : `UnboundLocalError` |
| 0.3-q65 | 4.5 `optimiser-boucles` | Croire que s'arrêter tôt garde toujours le résultat | « Une optimisation peut casser un résultat juste. » | a 3000, b 3000, c 0 : justes. d : 3000 au lieu de 3500 |
| 0.3-q66 | 4.5 `optimiser-boucles` | Choisir la plus rapide, ou continuer sans but | « Arrête-toi quand le but est atteint. » | 4,635 / 0,014 / 0,010 s ; 4,244 / 0,009 / 0,006 s |

## Non exécuté

- q54 et q61 : les gains sont calculés à partir des durées relevées. Aucune étape n'a été réellement accélérée.
- q55 : la réponse vient de la définition de `tottime`. Le travail propre de `plan_routes` n'a pas été ramené à zéro.
- q56 : 300, 600 et 44 850 appels sont calculés.
- q57 : `time` a été lancé avec le Bash de macOS, pas celui d'Ubuntu.
- q59 : les quatre demandes ont été écrites avec un générateur.

## Questions liées à une commande ou à une sortie précise

À revoir si la leçon change :

- 4.1 : q52 (`perf_counter`, `start` lu une seule fois).
- 4.2 : q55 et q56 (colonnes de `cProfile`), q57 (`cProfile`, puis `time`).
- 4.3 : q58 (`del`, `get_traced_memory`), q60 (`take_snapshot`, `reset_peak`, `stop`).
- 4.4 : q61 (sortie de la commande `timeit`), q62 (`timeit.repeat`, `number`), q63 (`-s`).

q53, q54, q59, q64, q65 et q66 dépendent surtout d'une idée.

## Points à faire juger par l'expert

- q52 : même défaut que l'encadré « Chaque étape est plus longue que la précédente ». La question est autre : retrouver la durée de chaque étape. Ici, la plus grande valeur affichée n'est pas la bonne.
- q53 : prévoir la croissance prépare le chapitre 6. La question reste sur des rapports lus dans un tableau, sans notation O.
- q61 : proche de `timeit-1` et de « Le gain vaut-il la peine ? » par la multiplication. Après la relecture expert, la question ne demande plus le calcul, mais le fichier pour lequel la version B vaut la peine.
- q63 : même idée que l'exemple 3 de la leçon 4.4, avec d'autres opérations. `clear` vient du module 0.1. `.reverse()` n'est pas enseigné : l'énoncé l'explique.
- q66 : `map` vient du module 0.1, mais `itemgetter` et `__getitem__` ne sont pas expliqués. C'est voulu : cette version doit être difficile à relire.

## Équilibre

Bonne réponse : a 4, b 4, c 3, d 4. Longueur (égalités comprises) : la plus longue 4 fois, la plus courte 5 fois. Niveaux : 1 × 2, 2 × 8, 3 × 5 (après la relecture expert).

## Contrôle

`outils/qcm.py … --valider` : 0 bloquant, 0 alerte.

## Relecture expert

0 bloquant, 3 importants (q53, q61, q63), 4 mineurs (q53 deux fois, q64, q66) : tous corrigés le 27 décembre 2026.
