---
id: "0.2-ex39"
titre: "Lire une pull request et vérifier un rapport de bug"
module: "0.2"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Lire une pull request et vérifier un rapport de bug

**Objectif évalué** : O6 — publier son code sur GitHub, ouvrir une pull request et lire le résultat de GitHub Actions.

## Contexte

Koffi et Aïcha, à Lomé, construisent le site de la coopérative de karité de Kara. Leur dépôt GitHub reçoit maintenant des issues et des pull requests. Deux erreurs reviennent souvent.

- Une pull request est fusionnée, mais l'issue reste ouverte : le mot-clé de fermeture était mal écrit.
- Un rapport de bug arrive sans le résultat obtenu, ou sans les versions. Koffi doit poser des questions avant de corriger.

Tu écris deux petites fonctions de contrôle en Python. Elles ne lancent pas Git et ne touchent pas GitHub : elles lisent seulement du texte. Les règles viennent de la leçon « Les issues : signaler et suivre un problème », du chapitre 9.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions. Deux listes sont déjà écrites en haut du fichier :

- `CLOSING_KEYWORDS` : les neuf mots-clés de fermeture de la leçon, en minuscules ;
- `BUG_REPORT_SECTIONS` : les quatre rubriques d'un rapport de bug, dans l'ordre de la leçon.

### 1. `find_closed_issues(description)`

```python
def find_closed_issues(description: str) -> list[int]:
```

`description` est le texte complet de la description d'une pull request. La fonction renvoie les numéros des issues que la fusion fermera. Rappel de la leçon : la pull request vise la branche par défaut, `main`. La fonction reçoit seulement le texte, elle ne vérifie donc pas la branche.

Voici les règles, tirées de la documentation de GitHub citée dans la leçon :

1. Découpe la description en mots avec `split()`, sans argument. Les espaces et les sauts de ligne séparent les mots.
2. Un mot est un **mot-clé** s'il est dans `CLOSING_KEYWORDS`. Les majuscules sont acceptées : `FIXES` et `Fixes` valent `fixes`.
3. Un deux-points collé à la fin du mot-clé est accepté : `Closes:` vaut `closes`.
4. Le mot entier doit être un mot-clé. `hotfix` ou `Corrige` ne sont pas des mots-clés.
5. Une issue se ferme si le mot **juste après** le mot-clé commence par `#`, suivi d'au moins un chiffre.
6. Le numéro, ce sont les chiffres écrits juste après `#`. Il s'arrête au premier caractère qui n'est pas un chiffre : `#14,` donne `14`.
7. Chaque numéro a besoin de son propre mot-clé. Dans `Closes: #14, #15`, seule l'issue 14 se ferme.
8. Un `#12` sans mot-clé devant n'est qu'un renvoi : il ne ferme rien.

La fonction renvoie une liste d'**entiers** (`int`), triés du plus petit au plus grand, sans doublon. Si rien ne se ferme, elle renvoie `[]`.

Seule la forme `#12` est traitée. La forme `compte/depot#12` désigne une issue d'un **autre** dépôt. Elle ne compte pas ici : la fonction renvoie seulement les issues du dépôt de la pull request. Avec la règle 5, ce mot ne commence pas par `#` : il est donc ignoré.

Ta fonction cherche les mots-clés dans tout le texte. Dans les tests, ils sont sur la dernière ligne, comme dans l'exemple 2 de la leçon.

### 2. `find_missing_sections(report)`

```python
def find_missing_sections(report: str) -> list[str]:
```

`report` est la description d'un rapport de bug, écrite en Markdown. La fonction renvoie la liste des rubriques de `BUG_REPORT_SECTIONS` qui manquent dans le rapport.

**Ce qui fait un titre de rubrique.** Une ligne est un titre si son premier mot est exactement `##`. Le reste de la ligne est le titre.

- `## Versions` est un titre. `# Versions` et `### Versions` n'en sont pas : ce sont des lignes ordinaires.
- `##Versions`, sans espace après `##`, n'est pas un titre non plus. Markdown demande cette espace.
- Les espaces en trop ne comptent pas : au début et à la fin de la ligne, entre `##` et le titre, entre les mots.
- Les majuscules ne comptent pas : `## VERSIONS` et `## résultat attendu` sont de bons titres.
- Le titre doit être écrit en entier : `## Résultats obtenus` ou `## Résultat` ne valent pas `Résultat obtenu`.

**Ce qui fait une rubrique présente.** Une rubrique va de son titre jusqu'au titre `##` suivant, ou jusqu'à la fin du texte. Un autre titre `##`, comme `## Contexte`, termine aussi la rubrique d'avant.

- La rubrique est **présente** si elle contient au moins une ligne non vide.
- Une rubrique **vide** compte comme **manquante**. Une ligne faite seulement d'espaces est une ligne vide.
- Une rubrique dont le titre n'existe pas est manquante, bien sûr.

La fonction renvoie les rubriques manquantes **dans l'ordre de `BUG_REPORT_SECTIONS`**, quel que soit l'ordre du rapport. Écris-les comme dans cette liste, avec leurs majuscules : `"Résultat obtenu"`. Si rien ne manque, elle renvoie `[]`.

## Outils Python utiles

Tu connais la plupart de ces outils depuis le module 0.1. `removesuffix()` est nouveau.

| Outil | Ce qu'il fait | Exemple |
| --- | --- | --- |
| `texte.split()` | Découpe en mots, sur les espaces et les sauts de ligne | `"a  b\nc".split()` donne `['a', 'b', 'c']` |
| `texte.splitlines()` | Découpe en lignes | `"a\nb".splitlines()` donne `['a', 'b']` |
| `texte.lower()` | Passe en minuscules | `"FIXES".lower()` donne `'fixes'` |
| `texte.removesuffix(fin)` | Retire `fin` si le texte finit par elle, sinon ne change rien | `"Closes:".removesuffix(":")` donne `'Closes'` |
| `texte.startswith(debut)` | Dit si le texte commence par `debut` | `"#12".startswith("#")` donne `True` |
| `car.isdigit()` | Dit si un caractère est un chiffre | `"7".isdigit()` donne `True` |
| `" ".join(mots)` | Recolle des mots avec une espace | `" ".join(["a", "b"])` donne `'a b'` |
| `set()` et `sorted()` | Retirer les doublons, puis trier | `sorted({3, 1})` donne `[1, 3]` |

## Exemples

Les cas de la fonction 1 viennent du mini-exercice 1 de la leçon « Les issues ».

```python
>>> find_closed_issues("Le prix du kilo était un texte.\n\nFixes #12")
[12]
>>> find_closed_issues("Corrige #13")
[]
>>> find_closed_issues("Closes: #14, #15")
[14]
>>> find_closed_issues("RESOLVED #16")
[16]
>>> find_closed_issues("Voir #18")
[]
>>> find_closed_issues("Resolves #10, resolves #3, resolves #10")
[3, 10]
>>> find_missing_sections("## Étapes pour reproduire\n1. Taper 3.\n## Résultat attendu\n## Versions\n- Python 3.14.3\n")
['Résultat attendu', 'Résultat obtenu']
>>> find_missing_sections("")
['Étapes pour reproduire', 'Résultat attendu', 'Résultat obtenu', 'Versions']
```

Dans l'avant-dernier exemple, `## Résultat attendu` est présent, mais vide. `## Résultat obtenu` n'existe pas.

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/39-issues-et-pull-requests
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
