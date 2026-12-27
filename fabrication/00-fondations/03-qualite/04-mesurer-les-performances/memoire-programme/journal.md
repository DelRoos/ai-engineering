# Journal de fabrication — `0.3/memoire-programme`

## Recherche — 27 décembre 2026

### Décisions
- Deux recherches web (français, anglais). Pages lues et citées : Python 3.14 `tracemalloc`, `sys`, « Built-in Functions » (fonction `open`) ; Python 3.12 « Built-in Functions » ; Linux man-pages `units(7)` ; après la relecture, `free(1)` et la page de Microsoft sur les réglages de WSL (`time(1)` retirée).
- Source autre que la doc de Python : `units(7)`, pour Ko, Mo et KiB. La page ne donne pas sa licence : « inconnue », citation courte seulement.
- Module 0.1, chapitre 12 relu : il mesure une liste et un générateur avec `sys.getsizeof` et appelle cela la taille en mémoire. La leçon précise que c'est la taille de l'objet seul, sans dire que le chapitre 12 a tort.

### Écarté
- PEP 454, `c-api/memory.html`, `resource.html`, `getrusage(2)`, page du paquet `time` d'Ubuntu : lues, non citées.
- Billets de blog des résultats (dev.to, Medium) : non lus.

### Doutes
- aucun (le doute sur `/usr/bin/time` est levé : la commande est retirée, voir « Corrections »).

## Extraction — 27 décembre 2026

### Décisions
- 15 faits, 7 sources (après corrections), citations recopiées du texte gardé dans `fabrication/pages/`.

### Écarté
- `compare_to`, `Filter`, `start(25)` : trop pour une première rencontre.

### Doutes
- aucun.

## Plan — 27 décembre 2026

### Décisions
- Deux tailles de fichier (un jour, cinq jours) : le rapport entre deux pics d'une même taille change trop avec la version (environ 20 en 3.14, 70 en 3.12, à cause du tampon de lecture). Ce qui est stable, c'est la façon dont chaque pic évolue.
- Récit : l'année de dix agences, estimée à plus de 12 Go, dépasse vraiment 8 Go. Une seule agence ferait environ 1,3 Go et tiendrait souvent.
- Cinq jours et non dix : avec dix jours, `year_total.py` dépassait nettement 2 s en 3.12.

### Écarté
- Créer le fichier de l'année (environ 830 Mo) : jamais. Le plus gros fichier de la leçon fait 1 139 023 octets.
- Complexité en mémoire (6.2) ; pourquoi un ensemble est rapide (chapitre 7).

### Doutes
- aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8 et 3.12.16, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Un script extrait les fichiers du texte de la leçon et les rejoue dans un dossier neuf, trois fois chacun : `audits/releves/python-3.14.txt` et `python-3.12.txt`.
- Mémoire du programme entier et durées, avec et sans suivi : `audits/releves/processus-et-duree.txt`.
- Aucun chemin n'apparaît dans les sorties : rien à adapter à Ubuntu. `find_line.py` affiche le numéro de ligne au lieu de la ligne brute de `tracemalloc`, qui contient un chemin long et des KiB.
- `read_one_by_one` emploie `yield` dans une boucle, vu au module 0.1, et non `yield from`.
- Le tampon est nommé en français simple, sans gras : l'entrée `buffer` du glossaire parle de l'éditeur.

### Différences entre 3.12 et 3.14
- Identiques : `sizes.py`, `find_line.py`, première version de `client_count.py`.
- `year_total.py` : 3,37 / 0,05 puis 16,75 / 0,05 Mo en 3.12 ; 3,50 / 0,17 puis 16,88 / 0,17 Mo en 3.14. Écart d'environ 0,13 Mo, dû au tampon de lecture (f12, f13).
- `client_count.py` corrigé : 0,35 Mo en 3.12, 0,48 Mo en 3.14.
- Le suivi ralentit plus en 3.12 qu'en 3.14.

### Écarté
- Une deuxième analogie (camion et pont) : retirée pour la longueur.

### Doutes
- Rien n'a été relevé sous Ubuntu ni sous WSL. La taille du tampon dépend du disque : le pic ligne par ligne peut y être un peu différent.
- Le gros fichier n'a pas été essayé : « ne répond plus » est le récit, « plus de 12 Go » est une estimation, présentée comme telle.
- Durées : reprises quand la machine était calme. Seul le rapport avec et sans suivi est dans la leçon. `year_total.py` dure alors environ 1 s en 3.14 et 2 s en 3.12, bien plus quand la machine est chargée.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le fichier pèse environ 830 Mo » | calcul : 227 819 × 365 × 10 |
| « Une lettre sans accent occupe un octet » | module 0.1, chapitre 13 (UTF-8) |
| « Un Ko vaut 1 000 octets, et un Mo… », « 1 KiB vaut 1 024 octets » | f11 (même page pour Ki) |
| « elle compte l'objet seul… » | f9, f10 |
| « Il suit la mémoire que Python réserve… » | f1 |
| Exemple 1 | relevés |
| « `get_traced_memory()` renvoie deux nombres… » | f2 |
| « Ce que Python avait réservé avant n'est pas compté » | f7, relevé `ru_maxrss` |
| « `reset_peak()` ramène le pic à la valeur actuelle » | f3 |
| « `stop()` arrête le suivi et efface… », « tu obtiens zéro » | f5 ; relevé « lecture après stop() » |
| Exemple 2, tailles et pics | relevés |
| « Elle fait en général 128 Ko… », « souvent 4 ou 8 Ko… » | f12, f13 |
| « près de 12 800 Mo » | calcul : 3,5 × 365 × 10 = 12 775 |
| « Une ligne occupe environ 23 octets » | calcul : 227 819 / 10 001 |
| « 184 octets pour le dictionnaire », « entre 44 et 48 », « plus de 320 octets » | relevé sur les 10 000 lignes (moyenne : 326 octets, sans la place dans la liste) |
| « environ quatorze fois plus » | calcul : 326 / 23 |
| « environ 12 300 Mo » | calcul : 3,37 × 3 650 |
| « `take_snapshot()` prend une photo… » | f6 |
| « de la plus grosse à la plus petite » | f8 |
| Exemple 3 | relevés |
| « La photo montre seulement ce qui est encore gardé » | f6 ; relevé : les copies `lines[1:]` n'y figurent pas |
| « le programme entier occupait 16 à 17 Mo » | relevé `ru_maxrss`, macOS |
| « Une bibliothèque écrite dans un autre langage peut… » | f1, déduction |
| « WSL 2 ne lui donne que la moitié de la RAM » | f14 |
| « environ 4 Go à tes programmes » | déduction de f14 |
| « lis la colonne `available` » | f15 |
| « environ quatre fois », « environ sept fois » | relevé des durées : 3,7 à 4,1 et 6,6 à 7,0 |
| Erreur 1 | f4 ; relevé « sans reset_peak » |
| Erreur 2, 3,49 Mo | relevé « piège » |
| Mini-exercice 1 | données inventées, calculs faits à la main |
| Mini-exercice 2 | relevés |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| octet (l', m.) | B | *byte* | Unité qui sert à compter la mémoire et la taille des fichiers ; un Ko vaut 1 000 octets, un Mo 1 000 000 d'octets | « baït » | 0.3 |
| pic de mémoire (le) | B | *peak* | Plus grande quantité de mémoire occupée par un programme pendant une mesure ; la RAM doit pouvoir la contenir | « pik » | 0.3 |
| buffer (le) | A | tampon | Petite zone de mémoire où un programme garde des données en attente : le texte d'un éditeur avant l'enregistrement, ou le bloc d'un fichier en cours de lecture | « beu-feur » | 0.2 |

La ligne « buffer » élargit une entrée existante (`buffer`, module 0.2) : à remplacer, pas à ajouter.

## Corrections — 27 décembre 2026 (relecture expert 1)

### Appliqué
- I1 : conclusion du mini-exercice 1 (c'est A qui change de verdict).
- I2 : `sizes.py` prend toutes ses mesures avant le premier `print`, sur 5 000 numéros. Avec 10 000, la valeur restait près d'un arrondi (555,3 et 555,5 Ko). Avec 5 000 : 276,8 Ko en 3.12 et 277,2 Ko en 3.14, donc 277 dans les deux cas.
- I3 : page de Microsoft lue en français (f14), `free(1)` lue pour `available` (f15). La page de Microsoft dit « WSL 2 » : la leçon aussi. `free -h` n'a pas été lancé sous Ubuntu ; aucune sortie n'est montrée.
- I4 : boucle unique donnée en entier ; relevé « find_line.py corrigé », même résultat.
- M1, M3, M4, M5, M6, M7 : appliqués. M7 : glossaire non touché.
- M2 : paragraphe `/usr/bin/time` retiré, faute de place, avec sa source `time(1)`. Le doute sur sa présence dans Ubuntu ne concerne donc plus la leçon.
- Tout le code rejoué en 3.12.16 et 3.14.8 dans un pseudo-terminal, trois fois : `audits/releves/python-3.12.txt` et `python-3.14.txt`.
- Pour la longueur : quatre phrases raccourcies, une consigne retirée (enlever `tracemalloc` après l'enquête).

### Refusé
- Rien.

### Doutes
- Ce qui se passe vraiment sous WSL quand la mémoire déborde n'a pas été essayé.
- La moitié de la RAM vaut par défaut : un réglage de WSL peut la changer.
