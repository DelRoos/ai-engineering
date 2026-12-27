# Exercice 0.3-ex11 — Remonter à la cause

Dossier : `00-fondations/03-qualite/exercices/11-remonter-a-la-cause/` ; objectif O3 ; difficulté 1.
Rédigé le 27 décembre 2026. Leçons entraînées : `trace-erreur`, puis `debogueur` ou `pdb`, au choix.
Aucun réseau, aucune dépendance nouvelle. L'apprenante n'écrit pas de test : `lancer_tests.py` n'est pas copié.

## Conception

Compagnie de bus fictive à Thiès, prix inventés. Trois fichiers : `sales_file.py`, `fares.py` (juste), `day_report.py`.

| Panne | Symptôme | Cause | Dans le traceback ? |
| --- | --- | --- | --- |
| 1 | `KeyError: 'Dakar\n'` dans `fares.py` | `read_sales` (`sales_file.py`) garde le retour à la ligne | non : fonction déjà terminée |
| 2 | `ValueError` dans `fares.py` : 0 billet | `price_sales` (`day_report.py`) oublie les enfants | oui, un étage plus haut |
| 3 | 37 300 au lieu de 29 300, sans message | `remove_cancelled` retire dans la liste qu'elle parcourt | aucun traceback |

- Le 0.1 enseigne tout : `strip`, `split`, `next`, danger de modifier une liste parcourue (chapitre 5).
- `fares.py` est la dernière ligne des deux tracebacks. L'énoncé dit que les prix sont justes, pas que le fichier l'est :
  la question finale le demande.
- L'énoncé nomme `paid` pour la panne 3 : il faut une valeur vérifiable. Il ne dit pas si le bug est avant ou après.
- L'énoncé ne montre aucun traceback, seulement le type d'erreur : même texte avec toutes les versions de Python.

## Valeurs de `enquete.py`

Lues avec pdb sur le code de départ, en suivant l'ordre de l'énoncé, avec Python 3.12.16, 3.14.8 et 3.15.0 : mêmes nombres.

- `CHILDREN_AT_CRASH = 12` : `sale` au moment de la panne 2, après un `u`.
- `PAID_COUNT = 8` : `len(paid)` juste après `remove_cancelled` (7 est le nombre juste, 10 le nombre de lignes).
  Cette valeur ne dépend pas des pannes 1 et 2. Après l'appel, `len(sales)` vaut 8 aussi : c'est la même liste.

Les gestes dans VS Code n'ont **pas** été essayés.

## Vérification

Six étapes dans l'ordre de l'énoncé : panne 1, valeur, panne 2, valeur, panne 3, programme propre (ni `print`, ni
`breakpoint()`, bilan de l'énoncé affiché). Arrêt au premier problème, les suivantes sont `skipped`.
Un seul sous-processus, et aucun pytest imbriqué. `breakpoint()` est neutralisé, puis signalé à la fin.

Une réparation au mauvais endroit est refusée sur un comportement seulement : avec `strip` dans `fares.py`, la recette
est juste, mais les voyageurs sont comptés sous `'Touba\n'`. Si tout le bilan est juste, elle est acceptée.

## Variantes jouées (copies temporaires, Python 3.15 puis 3.12)

- Acceptées (8) : `csv.DictReader` ; `splitlines` ; `rstrip("\n")` et parcours d'une copie ; `town.strip()` et boucle
  `append` ; nombre de billets calculé dans `read_sales` ; `pop` en ordre inverse ; `strip` dans `price_sales` **et**
  `count_by_town` ; `strip` superflu dans `fares.py`.
- Refusées (25) : `strip` dans `fares.py` ou `price_sales` seulement ; `\n` ajouté aux clés ; `line[:-1]` ;
  `FARES.get(town, 0)` (2) ; `try/except` ; contrôle du zéro retiré (2) ; `max(1, …)` ; `adults or children` ; double
  passage de `remove_cancelled` ; panne 3 non corrigée ; total en dur ; notes : texte, 0, 7, `None` ; erreur de syntaxe (2) ;
  `return` effacé ; `breakpoint()` ; `pdb.set_trace()` ; `print` dans une fonction, ou dans le bloc principal.

## Contrôles

- `check.py --cible solution` : 6 réussis, 2,4 s deux fois (charge 22) ; 3,5 s au premier lancement.
- Starter : 1 échec, 5 mis de côté, aucun réussi, un seul message.
- `ruff check` et `ruff format --check` : verts.
- Fonctions de `check.py` appelées en mémoire : 24 mutants sur 24 repérés, aucune réponse bidon acceptée, 0 constat
  statique. **`check.py --production` : non lancé**, à la demande de l'intégrateur. Mémoire non mesurée.

## Limites

- La vérification ne sait pas si les valeurs ont été lues ou devinées. L'énoncé le dit.
- `pdb.set_trace()` oublié est refusé, mais le message parle de la panne 1 (« Quitting debugger »).
- Une boucle sans fin dans une fonction n'est arrêtée que par la limite générale de `check.py` (120 s).
