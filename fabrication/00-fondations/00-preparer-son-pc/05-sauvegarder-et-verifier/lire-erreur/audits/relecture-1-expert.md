# Relecture expert — `lire-erreur`

Date : 2026-12-03  
Leçon relue : `00-fondations/00-preparer-son-pc/05-sauvegarder-et-verifier/lire-erreur/lecon.mdx`

## Bloquants

- [bloquant] `lecon.mdx:31` et `lecon.mdx:73-86` — Affirmation et exemple techniquement faux pour Python 3.11+ (version requise par `AGENTS.md` § 5) — La leçon affirme : « si tu oublies une parenthèse fermante à la ligne 4, Python signale souvent l'erreur à la ligne 5 », et l'Exemple 2 montre `SyntaxError: invalid syntax` à la ligne 5 sur `print("Stock mis à jour")` à cause d'une parenthèse non fermée à la ligne 4. Exécuté sous Python 3.13.4 (`x = (10 + 20\nprint(123)`), Python 3.10+ pointe directement à la ligne 4 avec `SyntaxError: '(' was never closed` (et non à la ligne 5 avec `invalid syntax`). Un apprenant qui reproduit l'exemple verra un message et une ligne différents. — Remplacer l'exemple de parenthèse oubliée par un cas qui provoque réellement une `SyntaxError` décalée en Python 3.11+ (par exemple un opérateur laissé en fin de ligne 4 suivi d'un mot-clé comme `if` ou `for` à la ligne 5, ou une virgule oubliée dans une liste multi-ligne), et adapter le texte ligne 31 en conséquence.

## Majeurs

- [majeur] `lecon.mdx:11` — Imprécision technique et fidélité à la source — La phrase « Ce bloc liste toutes les fonctions traversées avant l'arrêt du programme » laisse croire que toutes les fonctions appelées depuis le début du script apparaissent dans le traceback. En réalité (et conformément à la source `python-errors`, fait `f4` : *context where the exception happened*), le traceback ne liste que la pile des appels **encore en cours** au moment où l'erreur survient (les fonctions déjà terminées n'y figurent pas). — Reformuler en : « Ce bloc liste les appels de fonctions encore en cours au moment où l'erreur se produit ».
- [majeur] `lecon.mdx:39` — Comportement faux attribué à `check.py` et fait non sourcé — La phrase « Dans **`pytest`** (et dans `check.py`), chaque test exécuté est résumé par un caractère. Un point `.` indique qu'il réussit, et un `F` indique qu'il échoue » est fausse pour `check.py`. Exécuté sur `python outils/check.py templates/exercice`, `check.py` n'affiche ni `.`, ni `F`, ni `FAILURES`, ni `>`, ni `E` : il affiche son propre résumé en français (`✗ templates/exercice : 6 failed in 0.19s` suivi de `→ NotImplementedError: ...`). Par ailleurs, les détails sur `FAILURES`, `>` et `E` de `pytest` ne sont pas sourcés dans `sources.yaml`. — Retirer `(et dans check.py)` de cette phrase pour ne parler que de `pytest`, et ajouter la source correspondante dans `sources.yaml` pour la section `FAILURES` de `pytest`.
- [majeur] `assets/lire-erreur-schema.svg:1-41` — Non-conformité au `docs/guide-pedagogique.md` § 1.7 (lisibilité mobile) — Le SVG utilise `viewBox="0 0 760 360"` avec des tailles de police de `12` à `13` px (`18` px pour le titre). Réduit sur un écran de 360 px de large (facteur ~0,47), le texte tombe à ~6 px, bien en dessous du minimum de 14 px exigé par le guide pédagogique § 1.7. — Réduire la largeur du `viewBox` (ou passer à une disposition verticale) et augmenter les tailles de police pour garantir au moins 14 px effectifs à 360 px de large.
- [majeur] `lecon.mdx:33` — Terme technique en gras absent du glossaire — `**exception**` est introduit en gras comme notion technique, mais il est absent de `docs/glossaire.md`. — Ajouter `exception (l', f.)` (catégorie B, module `0.0`) dans `docs/glossaire.md`.

## Mineurs

- [mineur] `lecon.mdx:15` — Analogie incomplète au regard de `docs/guide-pedagogique.md` § 1.4 — L'analogie de la panne de courant explique bien ce qu'elle montre, mais n'indique pas où elle s'arrête. — Ajouter une phrase courte précisant la limite de l'analogie (par exemple : contrairement à une prise, la dernière ligne du traceback donne aussi la nature exacte du problème).
- [mineur] `lecon.mdx:23` vs `lecon.mdx:25` et `assets/lire-erreur-schema.svg:37` — Incohérence de libellé — La liste numérotée appelle la 3e zone `le CHEMIN`, alors que le texte alternatif de l'image et le schéma affichent `PAR OÙ`. — Uniformiser le libellé entre le texte et le schéma (`le CHEMIN` ou `PAR OÙ`).
- [mineur] `lecon.mdx:92-95` — Sortie de commande tronquée sans indication — L'exécution réelle de `python outils/check.py templates/exercice` affiche deux lignes supplémentaires d'aide en français après `→ NotImplementedError: ...`. — Afficher la sortie complète ou signaler la troncature.
- [mineur] `lecon.mdx:113` — Imprécision de formulation — L'encadré `<Erreur>` indique « Python ou le terminal affiche `FileNotFoundError: [Errno 2] No such file or directory: '...'` ». Seul Python affiche `FileNotFoundError` ; le terminal bash affiche `No such file or directory` sans nom d'exception Python. — Préciser « Python affiche `FileNotFoundError: ...` (et le terminal affiche `No such file or directory`) ».
- [mineur] `lecon.mdx:39` — Rappel de définition manquant — `**`pytest`**` est mis en gras sans rappel de définition en une phrase (`docs/guide-pedagogique.md` § 3). — Ajouter un court rappel (« l'outil qui lance les tests automatiques ») ou retirer le gras si le terme a déjà été défini dans une leçon précédente du même chapitre.

## Termes à ajouter au glossaire

- `exception (l', f.)` | Catégorie B | *exception* | Erreur qui survient pendant l'exécution d'un programme dont la syntaxe est valide | — | 0.0

*(Note : `de bas en haut`, `le mot-clé de l'erreur` et `l'endroit exact` relevés par `tableau-faits.md` sont des mises en gras d'emphase typographique et non des termes techniques à ajouter au glossaire ; `pytest` et `traceback` sont déjà présents dans `docs/glossaire.md`.)*

## Faits non vérifiés

- Le rendu visuel final sur la plateforme Next.js (`outils/production/visuel.py`) et la compilation MDX complète avec le cadre du chapitre n'ont pas été testés sur cette leçon isolée.
- Le dossier `pages/` étant vide dans le dossier de fabrication, la fidélité aux sources a été vérifiée à partir des citations extraites dans `sources.yaml` et par exécution directe sous Python 3.13.4 et `outils/check.py`.
