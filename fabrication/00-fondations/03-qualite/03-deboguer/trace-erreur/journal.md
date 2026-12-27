# Journal de fabrication — `0.3/trace-erreur`

## Recherche — 27 décembre 2026

### Décisions
- Pages choisies par l'intégrateur et relues : MIT 6.031 « Reading 13: Debugging », Eric Lippert « How to debug small programs ». Pages ajoutées : Python 3.14 `csv` et `statistics`.
- MIT : CC BY-SA 4.0 (dit en bas de la page). Lippert : pas de licence relevée. Les deux sont résumés, sans traduction longue.

### Écarté
- `traceback` (module) et les options `--tb` de pytest : hors périmètre.
- Aucune recherche web générale : les pages fixées par les règles communes couvrent les questions.

### Doutes
- La phrase du MIT sur les bibliothèques parle de TypeScript. La leçon le dit, puis étend l'idée à Python comme un conseil.

## Plan — 27 décembre 2026

### Décisions
- Une seule paire de fichiers contient les deux bugs. Le plantage (montant en texte) cache le second (`transfers[1:]`), comme dans un vrai programme. La leçon annonce les deux avant le code.
- Point central, absent du module 0.1 : la fonction fautive a déjà fini, donc elle n'est pas dans la pile.
- `amount = '7000'` dans le rapport de pytest est un indice du second bug ; la leçon demande de le noter.

### Écarté
- `statistics.mean` : deux tracebacks enchaînés dans le relevé. `fmean` en donne un seul, de deux frames.
- La méthode complète et le carnet (leçon 3.5), le débogueur (3.2).

### Doutes
- aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8, pytest 9.0.3, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Les fichiers sont tirés du texte de la leçon et rejoués dans l'ordre, dans un dossier neuf : `audits/releves/`, 23 relevés.
- Adapté à Ubuntu dans la leçon et dans les relevés : le dossier temporaire devient `/home/awa/frais-trace-erreur`, le dossier de la bibliothèque devient `/usr/lib/python3.14/`. `platform darwin` reste dans les relevés, pas dans la leçon.
- `day_report.py` et `day_average.py` ont aussi été lancés avec Python 3.13 : même traceback, sauf le numéro de ligne dans `statistics.py` (514 au lieu de 201).
- Terme « debug » : le glossaire l'a déjà en catégorie A, avec « débogage » comme équivalent. La leçon suit le glossaire.
- « Trois contrôles, contre sept au plus » est un calcul, sans source : 8, 4, 2, 1 étapes ; huit étapes ont sept frontières.

### Écarté
- Afficher `paid` en entier : ligne trop longue pour un téléphone. `len(paid)` suffit.

### Doutes
- Python 3.12.16 a été relevé après la première version (`audits/releves-3.12/`), sous macOS. Le chemin réel de `statistics.py` chez Awa n'a pas été relevé.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « L'endroit où un programme casse n'est pas toujours… » | f1 |
| « La dernière ligne dit que Python ne sait pas comparer… » | relevé 01 |
| « Quand une fonction reçoit une valeur interdite… » | f3 |
| « La mauvaise valeur a pu traverser plusieurs fonctions justes… » | f2 |
| « Le module `csv` ne convertit rien tout seul… » | f9 (réglage par défaut) ; relevé 03 |
| « Pour juger une fonction, compare… » | déduction de f2 et f3 |
| « Avec Python 3.12… seulement des `^` » | relevés 3.12 n° 01 et 02 |
| « il affiche `19333.333333333332` », puis `19500.0` | relevés 06 et 23 |
| « tu retrouves `len(paid)=2` sous `Captured stdout call`… » | leçon 2.3 ; relevé 22 |
| « `read_day` n'y apparaît nulle part » | relevé 01 |
| « La pile d'appels contient seulement les fonctions en cours » | module 0.1 (`lire-erreur`) et glossaire ; relevé 01 |
| « `fmean`… calcule une moyenne à virgule » | f11 |
| « Le code d'une bibliothèque est sans doute plus fiable… » | f4 |
| « Remonte jusqu'à la première frame de ton dossier » | f5 (chercher son propre code) ; relevé 02 |
| « S'il contient `site-packages`… » | module 0.1, chapitres 17 et 19 |
| « pytest… `amount = '7000'` » | relevé 03 |
| « ne plante plus », 127 FCFA | relevés 06 et 07 |
| « tu lis `assert 127 == 347` » | relevé 08 |
| « Choisis une frontière vers le milieu » | f6 |
| « déjà fausse : avant ; juste : après » | f7 |
| « Trois contrôles suffisent… jusqu'à sept » | calcul de l'auteur |
| `len(paid)=2`, puis `len(transfers)=3` | relevés 09 et 10 |
| « `csv.DictReader` les a déjà mis à part » | f10 (enseigné en leçon 2.2) |
| 347 FCFA, `1 passed` | relevés 12 et 13 |
| Erreur 1 : `day_average.py` plante toujours | relevés 04 et 05 |
| Erreur 2 : `len(paid)=3` au-dessus du total | relevé 15 |
| « un `print` de contrôle modifie le programme… » | f8 |
| « `grep` affiche le fichier et la ligne… » | relevés 11 et 14 |
| Mini-exercice 1 | relevés 16 et 17 |
| Mini-exercice 2 | relevés 18 à 21 |

## Glossaire proposé

Aucune ligne. « debug (le), débugger » existe déjà (catégorie A, module 0.3), avec « débogage, déboguer » dans « Se dit aussi ».

## Corrections après relecture expert — 27 décembre 2026

Points 1 à 18 du rapport `audits/relecture-1-expert.md` appliqués, aucun refus.

- Point 3 : relevé avec un vrai Python 3.12.16 (pytest 9.0.3), leçon entière rejouée. Différences vues : seulement des `^`, jamais de `~` ; une ligne de repères en plus sous `return total_fees(paid)` et sous `total = fsum(data)` ; `statistics.py` ligne 510. Le rapport de pytest montré dans la leçon est identique, comme les autres sorties montrées.
- Point 11 : la phrase qui relie au module 0.1 est ajoutée. « L'ordre est le même » reste, car il s'agit ici du rapport de pytest.
- Point 5 : « un autre langage » est ajouté, car Awa ne connaît pas TypeScript.
