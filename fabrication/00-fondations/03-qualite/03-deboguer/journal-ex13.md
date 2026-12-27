# Exercice 0.3-ex13 — Bilan : mener l'enquête

Rédigé le 27 décembre 2026, d'après `consignes-exercices.md`. Leçons entraînées : `methode-debogage`, avec
`trace-erreur`, `debogueur` et `pdb`. `logging` n'est pas repris (ex12). Aucun réseau, aucune dépendance nouvelle.

## La boutique et les trois bugs

Boutique de crédit téléphonique à Tamatave, tarifs inventés, en ariary. Un seul fichier, `shop.py`.

1. **Un bord** : `>` au lieu de `>=` pour le bonus à 10 000 Ar. La même faute existe au seuil de 30 000 Ar :
   c'est l'étape 8 de la leçon (chercher ailleurs), et le cas voisin caché.
2. **Un état gardé entre deux appels** : `build_ticket` ajoute les options dans la liste du dictionnaire `PACKS`,
   commune à tous les clients. Ce n'est pas `=[]`. Alias et copies de listes : module 0.1, chapitre 6.
3. **Une valeur fausse née ailleurs** : `read_sales` laisse les montants en texte, donc `max` et `sorted`
   comparent des textes. Aucun plantage. Deux fonctions s'en servent : corriger le gagnant seul ne suffit pas.

Détails inutiles, tous vrais : billets neufs, passage vers midi. Le ticket refait après un relancement et le
gagnant juste d'avant-hier sont de vrais indices. L'énoncé donne la règle et le symptôme, jamais la cause.

## Conception

- **Ses tests** : un seul pytest imbriqué. `versions/rejoue.py` rejoue chaque test avec la version juste, puis avec
  un seul des trois bugs. Le programme est remis à neuf avant chaque test : un test de la plainte 2 qui compte
  sur les appels d'un autre test reste vert, et il est refusé. Noms des trois tests imposés, tests en plus libres.
- La version `bug_1` est fausse seulement à 10 000 Ar : le test doit rejouer le montant de la plainte.
- **Son code** : 20 scénarios calculés à la main, chacun dans un module chargé à neuf. Trois groupes par plainte :
  la plainte, des cas justes au départ, des cas voisins faux au départ (classement vérifié sur le starter).
  Une liste déjà rendue ne doit pas changer après un autre appel. Fil abandonné après 10 s.
- Le code d'une plainte n'est jugé que si son test est écrit. Le contrôle peut se lancer après chaque plainte.
- Un `breakpoint()` ou un `print` d'enquête resté dans `shop.py` est refusé, avec un message dédié.
- Le carnet et l'outil utilisé ne sont pas vérifiables : l'énoncé le dit.

## Variantes jouées (copies temporaires, pytest sur `tests/`)

48 variantes, toutes avec le résultat voulu, avec Python 3.15.0 et 3.12.16. Après une dernière retouche des
messages sur les tests, les 48 ont été rejouées avec 3.12, et 12 seulement avec 3.15.

- Acceptées (7) : solution ; `PACKS[pack] + options`, `> 9_999`, `import shop`, `parametrize`, `rank_clients` ;
  classe, fixture, `list()`, tri par `-montant`, test en plus ; `[:]` et `int` dans les deux fonctions ;
  `> … or == …` ; bloc `__main__` avec `print` ; forfaits en tuples et `list()`.
- Refusées, code (22) : départ ; un seul seuil ; `if amount == 10_000` ; seuil à 9 000 ; nombre à virgule ; option
  retirée après coup ; forfait en dur sans option ; Famille seule corrigée ; doublons ignorés ; radio retirée ;
  liste coupée à deux ; second nom pour la même liste ; `int` dans le gagnant seul ; `min` ; dernier de la liste ;
  nom en dur ; égalité inversée ; `print` ; `breakpoint()` ; syntaxe ; boucle ; fonction renommée.
- Refusées, tests (19) : non écrits ; fichier vide ; une seule plainte ; montant du frère ; 30 000 seul ; attendu faux
  (2) ; sans `assert` ; un seul appel ; appels dans deux tests ; autre forfait ; comparaison avec `PACKS` ;
  recharges de même longueur ; import oublié ; nom faux ; syntaxe ; test renommé ; `skip` ; `breakpoint()`.

## Contrôles

- `check.py --cible solution` : 7 réussis, 2,0 s (charge 5 à 20) et 2,8 s (charge 48).
- Starter : 7 échecs, trois messages (un par plainte), aucun test réussi.
- Mutants de `shop.py`, joués en mémoire contre les seuls cas cachés : 27 sur 27 repérés. Réponses bidon : 60 sur 60
  refusées. Ceux de `test_shop.py` n'ont pas été joués.
- Contrôles statiques de `check.py` appelés seuls (fuite, messages, documentation, secrets) : aucun constat.
- `ruff check` et `ruff format --check` : verts, starter compris.
- `check.py --production` : non lancé, à la demande de l'intégrateur. Mémoire non mesurée.
- `check.py` n'a pas été lancé avec 3.12 (PyYAML absent de cet environnement) : pytest y a été lancé directement.

## Limites

- Des appels placés hors des fonctions de test, ou dans une fixture de module, ne voient pas le bug : test refusé.
- Convertir avec `int` dans `find_winner` **et** `rank_clients` est accepté : le comportement est juste.
- Un test en plus qui échoue chez elle à cause d'une fonction qu'elle a ajoutée dans `shop.py` serait refusé :
  le contrôle remplace `shop.py`.
