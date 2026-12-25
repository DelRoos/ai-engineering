# Journal de production — `0.1/else-finally`

## Plan

- **Décisions** :
  - Couvrir en profondeur les deux clauses optionnelles `else` et `finally` du bloc `try`, en montrant l'ordre exact d'exécution dans tous les cas (succès, exception gérée, exception non gérée, `return`).
  - Fil rouge : Fatou et Ibrahima au marché de Sandaga (Dakar), avec la saisie des recettes et la clôture d'une opération de caisse.
  - Analogie : le comptage de caisse en fin de journée au marché (compter dans `try`, gérer un billet abîmé dans `except`, inscrire le total dans `else`, fermer le tiroir-caisse dans `finally`).
  - Illustrer le piège du `return` dans `finally` et rappeler le lien avec `with` (vu au chapitre 13).
- **Écarté** :
  - `raise` et `raise ... from` (leçons suivantes `raise` et `chainer-exceptions`), donc les exemples déclenchent des exceptions naturelles (`ValueError` via `int()`, `ZeroDivisionError` via `/`).
  - `except*` (groupes d'exceptions), hors programme du module 0.1.
- **Doutes** :
  - Aucun : tous les faits sont vérifiés dans la documentation officielle Python (`tutorial/errors.html`, `reference/compound_stmts.html`, `fr/3/tutorial/errors.html`).

## Rédaction

- **Décisions** :
  - Trois exemples exécutables autonomes : séparation `try`/`except`/`else`/`finally` sur la recette de Fatou, comportement de `finally` avec `return` et `ZeroDivisionError` non attrapée dans `try ... finally` sans `except`, et piège du `return` dans `finally`.
  - Deux encadrés `<Erreur>` : `try` trop large au lieu de `else`, et `return` dans `finally`.
  - Schéma SVG `else-finally-schema.svg` (`360 × 360`, texte >= 14 px, couleurs contrastées).
- **Écarté** :
  - Ne pas utiliser `raise` dans les exemples car `raise` est enseigné dans la leçon suivante.
- **Doutes** :
  - Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Dans une instruction `try ... except`, tu peux ajouter une clause `else` facultative après toutes les clauses `except` » | f1 |
| « Python exécute ce bloc `else` uniquement si le bloc `try` se termine sans lever d'exception » | f2 |
| « Python saute aussi le bloc `else` si le code du bloc `try` exécute un `return`, un `break` ou un `continue` » | f11 |
| « Tu risques alors d'attraper par accident une exception qui ne vient pas de l'opération ciblée » | f3 |
| « Si une erreur survient dans le bloc `else`, les clauses `except` qui le précèdent ne l'attrapent pas » | f11 |
| « La clause `finally` répond à un autre besoin : définir une action de nettoyage (*clean-up action*) qui doit s'exécuter dans toutes les circonstances » | f4, f14 |
| « En Python, `finally` est le mot-clé qui introduit ce bloc de fin garanti, toujours placé en dernier dans l'instruction `try` » | f1, f4 |
| « Quand une clause `finally` est présente, Python l'exécute toujours comme dernière tâche avant de quitter l'instruction `try` » | f5 |
| « Le bloc `try` (ou `except`, ou `else`) lève une erreur non attrapée : Python met l'erreur de côté, exécute `finally`, puis relance l'erreur » | f6 |
| « Le bloc `try` atteint un `return`, un `break` ou un `continue` : Python exécute `finally` juste avant d'effectuer cette sortie » | f7 |
| « Tu peux aussi écrire `try` suivi directement de `finally`, sans aucune clause `except` » | f12 |
| « Dans les programmes réelles, `finally` sert souvent à libérer des ressources externes » | f10 |
| « Attention à un détail technique pendant l'exécution de `finally` : les informations de l'exception mise en attente ne sont pas accessibles à l'intérieur de ce bloc » | f13 |
| « Si tu places une instruction `return` à l'intérieur du bloc `finally`, Python remplace la valeur de retour du bloc `try` par celle du bloc `finally` » | f8 |
| « Pire encore, si une exception était en attente, ce `return` l'efface silencieusement » | f9 |
| « Depuis Python 3.14, le compilateur émet d'ailleurs un avertissement `SyntaxWarning` si tu écris `return`, `break` ou `continue` dans `finally` » | f9 |

## Relecture expert

- **Verdict initial** : 0 bloquant, 4 majeurs, 6 mineurs.
- **Corrections appliquées** :
  - Précision de la limite de l'analogie (un `return` dans `finally` n'empêche pas `finally` de tourner, il écrase le retour et masque les erreurs ; suppression de la mention non sourcée d'une coupure brutale).
  - Ajout dans `sources.yaml` des citations exactes de `python-ref-try` (`try1_stmt`..`try3_stmt`, mise en attente d'exception dans `try`/`except`/`else`, `SyntaxWarning` en 3.14) et `python-doc-errors` (`f6b` pour `except`/`else`), et alignement des renvois dans `lecon.mdx`.
  - Titres des deux `<Erreur>` reformulés en symptômes courts observables.
  - Précision sur l'absence d'avertissement en Python 3.11–3.13 et définition courte de `SyntaxWarning`.
  - Découpage du paragraphe de 6 phrases, rappel de « gestionnaire de contexte », nuance dès la première phrase sur `else`, retrait de `propagation` de `plan.yaml`, et précision « la fonction » dans le mini-exercice 2.
