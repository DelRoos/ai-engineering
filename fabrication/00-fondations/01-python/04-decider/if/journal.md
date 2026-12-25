# Journal de production — 0.1/if

## Recherche et extraction

- Sources officielles Python lues via `outils/production/lire_page.py` :
  - `https://docs.python.org/3/tutorial/controlflow.html` (section 4.1 *if Statements*)
  - `https://docs.python.org/3/reference/compound_stmts.html` (section 8 *Compound statements* et 8.1 *The if statement*)
- 9 faits exacts extraits dans `sources.yaml` avec citations mot pour mot.

## Plan

- Fil rouge : Moussa gère les frais de livraison d'une boutique en ligne à Abidjan (tranches en FCFA).
- Prérequis respectés : aucune utilisation de `and`, `or`, `not`, `for`, `while`, `list` ou `def`, qui ne sont pas encore enseignés à ce stade. On utilise uniquement variables, nombres, comparaisons, `None` (`is not None`), f-strings et indentation.
- Analogie : poste de contrôle routier à plusieurs files entre Dakar et Thiès.

## Rédaction

### Décisions
- Garder des exemples 100 % autonomes et exécutables (variables fixées en début de bloc au lieu de `input()`).
- Illustrer l'ordre d'évaluation avec un exemple concret de piège (inverser l'ordre des tranches de livraison) et un `if` imbriqué utilisant `is not None` (vu juste avant dans `0.1/none`).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Une **instruction conditionnelle** (*conditional statement*) permet justement d'exécuter un bloc de code seulement si une condition est vraie. » | f1 |
| « En Python, l'instruction `if` est une instruction composée formée d'une ou plusieurs **clauses** (*clauses*). » | f2 |
| « Chaque clause commence par un en-tête terminé par deux-points (`:`), suivi d'un bloc d'instructions indenté. » | f2, f3 |
| « Si tu veux prévoir une action par défaut quand la condition est fausse, ajoute une clause `else:` au même niveau d'indentation que `if`. » | f4, f5 |
| « Le mot-clé `elif` est l'abréviation de *else if* (« sinon si ») et évite d'empiler des blocs trop indentés les uns dans les autres. » | f6 |
| « Python évalue les conditions de haut en bas, une par une, et s'arrête dès qu'il en trouve une vraie. » | f7 |
| « Il exécute alors uniquement le bloc correspondant et ignore toutes les clauses suivantes, même si leur condition serait aussi vraie. » | f7 |
| « Si toutes les conditions sont fausses, Python exécute le bloc `else` s'il est présent ; sinon, il ne fait rien et continue après la structure. » | f5, f8 |
| « Comme chaque niveau est décalé de quatre espaces, Python sait toujours à quel `if` appartient chaque `else`. » | f9 |
