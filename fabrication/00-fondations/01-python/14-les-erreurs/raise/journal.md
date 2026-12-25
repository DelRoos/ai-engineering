# Journal de production — `0.1/raise`

## Recherche

- **Pages lues** avec `outils/production/lire_page.py` :
  - `https://docs.python.org/3/tutorial/errors.html` (sections 8.3 et 8.4)
  - `https://docs.python.org/3/reference/simple_stmts.html` (section 7.8)
  - `https://docs.python.org/3/library/exceptions.html` (`BaseException`, `TypeError`, `ValueError`)
  - `https://docs.python.org/fr/3/tutorial/errors.html` (section 8.4)
- **Décisions** : garder la leçon centrée sur `raise ValueError(...)`, `raise TypeError(...)`, la règle `BaseException` et `raise` nu dans `except`.
- **Écarté** : `raise ... from ...` et `raise ... from None` (enseignés dans `0.1/chainer-exceptions`), création de classes d'exceptions personnalisées (enseignée dans `0.1/exceptions-perso`).

## Plan

- **Fil rouge** : Moussa à Dakar écrit un module de caisse pour calculer une remise. Sans `raise`, une donnée invalide renvoie `None` ou fausse les calculs suivants.
- **Mécanisme** :
  1. Pourquoi ne pas renvoyer `None` ou afficher un message silencieux.
  2. Syntaxe de `raise` et exigence `BaseException` / `Exception`.
  3. Choisir entre `TypeError` (mauvais type) et `ValueError` (bon type, valeur invalide).
  4. Passer un message clair entre parenthèses (vs `raise ValueError` sans parenthèses).
  5. `raise` nu dans un bloc `except` pour relancer l'exception active après journalisation ou nettoyage (et `RuntimeError` hors d'un `except`).
- **Doutes** : aucun ; tous les comportements sont vérifiés dans les docs officielles et seront exécutés en Python 3.11+.

## Rédaction

- **Décisions** :
  - Longueur ajustée (~1 240+ mots de prose) en ajoutant le paragraphe sur pourquoi éviter `raise Exception(...)` générique, sans remplissage.
  - Phrases raccourcies à 20 mots ou moins pour une lecture fluide sur téléphone.
  - Tous les exemples tournent en autonomie et leurs sorties ont été exécutées le 17 décembre 2026 via `contenu.py --executer`.
- **Écarté** : `raise ... from ...` et sous-classes de `Exception` (réservés aux deux leçons suivantes du chapitre 14).
- **Doutes** : aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « L'instruction `raise` te permet de forcer l'apparition d'une exception précise... » | f1 |
| « En français, la documentation officielle parle de lever ou de propager... » | f14 |
| « En Python, tu écris `raise` suivi d'une exception à déclencher. » | f1 |
| « Voici la règle stricte du langage : l'objet donné à `raise` doit être une instance ou une sous-classe de `BaseException`. » | f2, f8 |
| « En pratique, toutes les erreurs courantes que tu lèves dérivent de `Exception`... » | f2 |
| « La plupart des exceptions intégrées acceptent ainsi une chaîne qui explique... » | f10 |
| « Il est aussi possible d'écrire une classe sans parenthèses, comme `raise ValueError`. » | f3 |
| « Python crée alors l'objet erreur automatiquement sans argument. » | f3 |
| « Tu peux lever les exceptions intégrées de Python pour signaler une erreur... » | f9 |
| « La documentation officielle fixe une règle simple pour les distinguer : `TypeError` / `ValueError` » | f11, f12, f13 |
| « Puis tu écris `raise` tout seul sur une ligne, sans aucun argument. » | f4, f5 |
| « Ce motif courant sert à journaliser l'exception avant de la relancer. » | f4 |
| « En Python, l'exception en cours de traitement s'appelle une exception active... » | f6 |
| « L'instruction `raise` sans expression relance exactement cette exception active... » | f6 |
| « Si tu l'exécutes en dehors d'un bloc `except` actif, Python lève une `RuntimeError`. » | f7 |
