# Journal de fabrication — `0.3/tdd`

## Recherche — 27 décembre 2026

### Décisions
- Cinq pages lues avec `lire_page.py`. Martin Fowler (`TestDrivenDevelopment`, prévue par les règles communes) et Kent Beck (`Canon TDD`), qui a développé la méthode : le cycle et la liste de cas.
- Ajoutées : `DefinitionOfRefactoring` (définition), `SelfTestingCode` (corriger un bug, tests écrits après le code), et un cours d'OpenClassrooms, seule page en français (nom français, usage non général).

### Écarté
- Les pages qui parlent de TDD avec des agents IA : hors sujet à l'étape 0.
- Le débat sur le TDD et son histoire (règles communes).
- Le reste du cours d'OpenClassrooms : il ajoute un comportement pendant l'étape « Refactor », ce que Beck déconseille.

### Doutes
- La page d'OpenClassrooms n'indique pas sa licence. Elle est seulement citée et résumée.

## Extraction — 27 décembre 2026

### Décisions
- 14 faits, citations recopiées des fichiers de `fabrication/pages/`.

### Écarté
- La date de création du TDD : Fowler (fin des années 1990) et OpenClassrooms (années 2000) ne disent pas la même chose, et la leçon n'en a pas besoin.

### Doutes
- aucun.

## Plan — 27 décembre 2026

### Décisions
- Un exemple par tour, dans un seul dossier : la leçon est une suite de gestes.
- L'ouverture montre un test écrit après `rank == 10`. Le tour 2 écrit volontairement le même code : la différence vient de la liste, où le cas 20 attend avec son résultat.
- Les cas 9 et 11 servent à traiter le test vert dès le premier lancement.
- Le second mini-exercice utilise un vrai défaut du code obtenu : `return 0` avant `compute_fee`, donc un montant hors limites accepté au dixième transfert. Il montre la limite du TDD (la liste) et la correction d'un bug test d'abord.

### Écarté
- `parametrize` pour réunir les cas : utile, mais il cacherait l'avancée un test à la fois.

### Doutes
- aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8, pytest 9.0.3, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Les trois tours ont été joués une première fois à la main, puis tous les blocs de la leçon ont été rejoués dans l'ordre, dans un dossier neuf. Sorties brutes : `audits/releves/`, dans l'ordre des gestes.
- Rien n'a été relevé sous Ubuntu. Un seul chemin est montré (`ImportError`), remplacé par `/home/awa/frais-tdd/loyalty.py`, et la leçon le dit.
- Premier rouge : le module n'existe pas, `ModuleNotFoundError` (une sous-classe d'`ImportError`). La leçon passe donc par une fonction vide, pour obtenir `assert None == 220` avant d'écrire le calcul.
- Le schéma et la liste du texte ont les mêmes quatre numéros. « Trois gestes » désigne rouge, vert et refactoriser.
- « Quand t'en passer » est un conseil de la formation, écrit sans renvoi.
- Outil ouvert : une recherche dans `outils/contenu.py`, pour trouver la fonction qui compte les mots. Rien n'a été adapté au détecteur.

### Écarté
- Passer directement à `rank % 10` au tour 2 : possible, mais le test du vingtième serait vert d'emblée.

### Doutes
- `Did you mean: 'compute_loyal_fee'?` : doute levé après la relecture 1 (f16, depuis Python 3.12).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Recopier la valeur calculée supprime la double vérification » | f8 |
| « en français : développement piloté par les tests » | f14 (terme, sans renvoi) |
| « Tu commences par une liste de cas… trois gestes » | f1 |
| « Les tests précédents doivent réussir aussi » | f4 |
| « Tu modifies l'intérieur du code… » | f9 |
| « Il est facultatif à chaque tour » | f5 |
| « tu finis avec un tas de morceaux mal rangés » | f3 |
| « Barre un cas quand son test est vert, et ajoute… » | f6, f4 |
| « Écrire le test d'abord t'oblige à penser… » | f2 |
| « Python accepte cette fonction, qui renvoie `None` » | relevé `02-tour1-rouge.txt` |
| « `2 passed` », « `3 passed` »… | relevés `03` à `09`, `15`, `17` |
| « Le test du onzième attrape l'erreur… » | relevé `10-casse-11.txt` |
| « les tests du neuvième et du onzième deviennent rouges » | relevé `11-casse-9-et-11.txt` |
| « Écris d'abord un test qui montre le bug… » | f10, f11 |
| « Tous les développeurs ne travaillent pas en TDD » | f13 |
| « L'important est de les avoir, et qu'ils réussissent… » | f12, f15 |
| « Depuis Python 3.12, le message propose même le bon nom » | f16 ; relevé `13-faute-de-nom.txt` |
| « pytest affiche toujours `ERROR` » | relevé `13-faute-de-nom.txt` |
| « Le premier cas peut te faire changer d'avis… » | f7 |
| « Elle donnait 0, donc un transfert gratuit » | relevé `14-exo1-rouge.txt` (aucun refus) ; `0 % 10` vaut 0 |
| « le bug est reproduit » | relevé `16-exo2-rouge.txt` |

## Corrections (relecture 1) — 27 décembre 2026

### Décisions
- Version relue gardée dans `brouillons/v1.mdx`.
- 5 importants appliqués. Point 1 : le premier cas est le plus simple, les suivants font avancer le code. Point 2 : « juste assez de code » est défini au tour 3. Point 3 : solution courte, le cas -1 rejoint la liste et `7 passed` ne change pas. Point 4 : créer le fichier ou la fonction vide. Point 5 : coupes proposées faites.
- 12 mineurs appliqués. Point 11 : la page « What's New In Python 3.12 » a été lue dans la documentation 3.14 et ajoutée (`python-312`, f16). Point 13 : citation de f8 complétée. Point 14 : f15 ajouté.
- Point 15 : textes des cases 3 et 4 du schéma, texte alternatif et `<desc>` alignés ; image regardée après modification.
- Point 17 : l'URL d'OpenClassrooms redirige vers `openclassrooms.edu` (`url_finale` de `cccaf89ac3619a45.json`). Elle fonctionne ; la leçon garde l'URL d'origine.
- Aucune commande et aucun bloc de code n'ont changé. La suite complète des blocs a tout de même été rejouée dans un dossier neuf : mêmes résultats, relevés conservés inchangés.

- Longueur : mon premier compte (1 804 mots) venait d'un script qui retirait les commentaires MDX. `outils/contenu.py` les compte : 1 933 mots pour la v1. Une dizaine de phrases redites ont été coupées en plus des coupes proposées, pour finir sous 1 900 avec ce compte.

### Refusé
- Rien.

### Doutes
- L'absence de la suggestion sous Python 3.11 n'a pas été exécutée ; elle vient de la page lue.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| refactoring (le) | A | refactoriser, *refactor* | Modification de l'intérieur d'un code pour le rendre plus facile à lire et à changer, sans modifier ce qu'il fait vu de l'extérieur | « ri-fak-to-ring » | 0.3 |
| TDD (le) | A | *test-driven development*, développement piloté par les tests | Façon de programmer qui part d'une liste de cas, puis avance un test à la fois : écrire un test qui échoue, le faire réussir, ranger le code | « té-dé-dé » | 0.3 |
