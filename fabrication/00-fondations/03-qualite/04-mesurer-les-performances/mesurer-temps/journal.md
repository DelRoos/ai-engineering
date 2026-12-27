# Journal de fabrication — `0.3/mesurer-temps`

## Recherche — 27 décembre 2026

### Décisions
- Pages fixées par l'intégrateur et relues : Python 3.14 `time` et `timeit`, man7 `time(1)`.
- Pages ajoutées : manuel de Bash, « Pipelines », car le `time` tapé dans Ubuntu est celui de Bash et non `/usr/bin/time` ; Algorithmica, « Getting Accurate Results » ; cours « pando-python » (Carpentries, CC BY 4.0).
- Algorithmica : tous droits réservés, exemples en C++. Résumé seulement, et la note de source le dit.

### Écarté
- Chen et Revels, arXiv 1608.04295 : justifie le minimum, mais trop mathématique. La doc de `timeit` suffit.
- La phrase de Knuth : lue seulement comme citation dans le cours pando, pas dans le texte de 1974. Elle n'est pas citée.
- POSIX `time` : redondant avec Bash et man7.

### Doutes
- Réglé après la relecture expert (I1) : `user` et `sys` viennent maintenant du manuel de Bash et de `times(2)`.

## Plan — 27 décembre 2026

### Décisions
- `day_stats.py` a quatre étapes. Deux faux coupables : `count_bad_ids` (l'expression régulière, pari de Moussa) et la lecture (pari de Mireille). Le vrai est `count_clients`, que personne n'accuse.
- La leçon mesure et désigne l'étape, sans la corriger ni expliquer pourquoi (4.2, chapitres 6 et 7).
- `time_steps.py` importe `day_stats.py`, qui reste intact pour la 4.2.

### Écarté
- Un décorateur ou un gestionnaire de contexte pour chronométrer : une idée de plus, sans besoin ici.
- `process_time` : `time` montre déjà la différence entre calculer et attendre.

### Doutes
- aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Bash, Python 3.14.8 et 3.12.16. Six passages complets par version, sans compter les premiers essais. Passages gardés dans `audits/releves/` et `audits/releves-3.12/` : `01`, `02`, `06`. L'en-tête de chaque passage donne la charge du PC.
- **Toutes les sorties montrées viennent du même passage : `audits/releves/06-passe.txt`.** `time` : le plus court des quatre lancements (n° 2). `time_steps.py`, `time_sizes.py` et `ex2` : le premier relevé de la série. Rien n'est arrondi dans les blocs. Les tabulations de `time` sont remplacées par des espaces.
- **Le PC n'a jamais été calme** : d'autres agents travaillaient, avec une charge de 3 à 178. La leçon s'en sert comme exemple : 0,665 s (passage 06) contre 5,347 s (passage 02), même code, même Python.
- Les rapports tiennent d'un passage à l'autre : environ 92 % pour les clients au passage 06 ; de 8 000 à 1 000 lignes, environ 31 fois plus long.
- Suite rejouée dans un dossier neuf, avec les fichiers extraits de la leçon, en 3.12 et 3.14.
- Buts de 10 s et de 0,1 s : inventés, et dits inventés.

### Écarté
- Une durée pour l'effet d'un `print` : l'essai dans un faux terminal n'a donné aucune valeur utilisable. La leçon dit seulement que l'affichage s'ajoute à la mesure.
- « Le premier lancement est plus lent » comme constat : non observé chez nous (`07-premiers-lancements.txt`). La leçon l'écrit comme une possibilité, sans renvoi.

### Différences entre Python 3.12 et 3.14
- Résultats du bilan identiques, même forme de sortie, même ordre des étapes, même croissance.
- Aux moments les plus calmes, 3.12 est plus rapide sur `count_clients` (0,26 s contre 0,35 s aux premiers essais, non gardés en fichier). La leçon n'en parle pas : deux installations différentes, donc pas une comparaison des versions.
- La page de Python 3.14 dit que `perf_counter` ne recule pas dans CPython. En 3.12, `time.get_clock_info` donne aussi `monotonic=True` (`08-horloges.txt`), sous macOS.

### Non essayé
- Ubuntu sous WSL, et un PC Core i3.
- Une horloge système reculée pendant une mesure : fait tiré de la doc.

### Doutes
- Le Bash des relevés est celui de macOS. Le format `real`, `user`, `sys` d'Ubuntu n'a pas été relevé sur place.
- Sur Mac, la sortie de zsh sur une ligne a été vue une fois, avec le réglage par défaut (`zsh -f`).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « `time` laisse la commande finir, puis affiche trois durées » | f1, f2 |
| « `real` est le temps écoulé » | f2 |
| « `user`… », « `sys`… dans le noyau » | f3 (Bash) et f18 ; f17 (Bash) et f4 |
| « `user` + `sys` plus grand que `real` » | essai du relecteur expert, M2 (quatre processus) ; déduction |
| « `time sleep 2`… `real` dépasse un peu 2 s » | relevé 06, fin |
| « `user` + `sys` est proche de `real` : le programme calcule » | déduction de f2 à f4 ; relevé 06 |
| « Sur Mac, le terminal affiche tout sur une ligne » | relevé zsh, voir Doutes |
| « Seule la différence entre deux lectures compte, en secondes » | f5, f6 |
| « la deuxième lecture peut être plus petite que la première » | f9 |
| « `perf_counter` ne peut pas reculer » | f8 ; pour 3.12 : `Python/pytime.c` de CPython 3.12 et relevé 08 |
| « Compter les clients prend environ 92 % » | calcul : 0,4443 / 0,4831, relevé 06 |
| « ses 10 000 contrôles tiennent en un centième de seconde environ » | relevé 06 (0,0097 s) |
| « `real` compte aussi le démarrage de Python » | déduction de f2 |
| « un écart de 5 % dans les deux sens est normal » | f12 |
| « a varié de 0,67 s à 5,35 s » | relevés 06 et 02 |
| « Python et tes fichiers sont peut-être encore à lire sur le disque » | déduction, non observé (`07-premiers-lancements.txt`) |
| « mesure avec un fichier proche du vrai » | f13 |
| « Les valeurs hautes viennent en général des autres programmes » | f10 |
| « garde la plus petite durée » | f11 |
| « environ 31 fois plus grande » | calcul : 0,4264 / 0,0138, relevé 06 |
| « Un code très optimisé est souvent plus difficile à comprendre » | f14 |
| Buts et décisions du tableau | exemple inventé |
| « ne ferait gagner qu'environ 0,03 s » | relevé 06 (lecture : 0,0258 s) |
| Erreur 1 et erreur 2 | relevé 06, `err_abs` et `err_reset` |
| Mini-exercice 1 : le script attend | mesures inventées ; f15 |
| Mini-exercice 2 : la durée double à peu près | relevé 06, `ex2` |

f7 (`perf_counter` compte le temps de sommeil) n'est pas utilisé dans la leçon.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| temps écoulé (le) | B | *wall-clock time*, *elapsed time*, `real` | Durée vue sur une montre, du lancement à la fin d'un programme, attentes comprises | « ouol klok taïm » | 0.3 |
| temps processeur (le) | B | *CPU time*, `user` + `sys` | Temps pendant lequel le processeur travaille pour un programme, sans compter les attentes | « si-pi-you taïm » | 0.3 |

## Corrections après relecture expert — 27 décembre 2026

I1 à I5 et M1 à M6 appliqués. M7 : *regex* ajouté dans la leçon ; le glossaire est laissé à l'intégrateur.

- I1 : `man-time` est remplacée. La page séparée « Bash Variables » de gnu.org n'a pas répondu (délai dépassé à chaque essai). La source est donc le manuel officiel complet, sur une seule page, déjà gardé dans `fabrication/pages/` (lu le 18 décembre 2026) : même entrée `TIMEFORMAT`, licence GNU FDL. `times(2)` lue le 27 décembre 2026 ; sa page n'indique pas de licence. Faits f3 et f4 remplacés, f17 et f18 ajoutés.
- I3 : f16 retiré de `sources.yaml`.
- I4 : but aligné sur les règles communes. Une phrase dit qu'il porte sur la somme des quatre étapes, pas sur `real`.
- M2 : l'essai avec quatre processus est celui du relecteur, il n'a pas été refait.
- M4 : `Python/pytime.c`, branche 3.12, lu le 27 décembre 2026 : hors Windows, `perf_counter` y appelle l'horloge monotone.
- Aucune durée de la leçon n'est changée : une passe au calme reste à faire avec `releves-calme.sh` (dossier d'essai). Le script a tourné une fois sur le PC chargé, pour vérifier qu'il marche ; ses durées ne sont pas utilisées.
