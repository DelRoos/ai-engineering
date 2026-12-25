# Journal de production — `0.1/with`

## Plan

- **Décisions** :
  - Centrer la leçon sur l'instruction `with` appliquée aux fichiers : pourquoi `open()` + `close()` est risqué (oubli, erreur avant `close()`, perte d'écriture en tampon), le mécanisme interne du **context manager** (`__enter__()` et `__exit__()`), la fermeture garantie même en cas d'exception, et l'ouverture simultanée de plusieurs fichiers avec parenthèses (Python 3.10+).
  - Fil rouge : Kossi à Lomé qui tient le registre de livraisons d'une coopérative agricole en FCFA.
  - Analogie de la porte de chambre froide avec ressort de rappel au marché.
- **Écarté** :
  - L'écriture de ses propres context managers via une classe (`__enter__`/`__exit__`) ou `@contextmanager`, car les classes ne sont enseignées qu'au chapitre 15.
  - L'étude détaillée de `try ... except ... finally` (chapitre 14) et de `encoding="utf-8"` (leçon suivante `encodage`).
- **Doutes** :
  - Aucun : tous les faits sont vérifiés dans la documentation officielle Python (`tutorial/inputoutput.html`, `reference/compound_stmts.html`, `glossary.html`).

## Rédaction

- **Décisions** :
  - Trois exemples exécutables autonomes : ouverture/fermeture simple avec `f.closed`, fermeture garantie malgré une `ZeroDivisionError` (avec un `try ... except` brièvement expliqué comme aperçu du chapitre suivant), et ouverture simultanée de deux fichiers entre parenthèses.
  - Deux encadrés `<Erreur>` couvrant `ValueError: I/O operation on closed file.` et `SyntaxError` par oubli des parenthèses sur plusieurs lignes.
  - Schéma SVG `with-schema.svg` (`360 × 280`, texte >= 14 px, couleurs contrastées).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Cet appel libère tout de suite les ressources du système utilisées par le fichier » | f3 |
| « Appeler `f.write()` sans `with` ni `f.close()` risque d'empêcher l'écriture complète des données sur le disque » | f4 |
| « L'instruction `with` remplace ce mécanisme par une écriture beaucoup plus courte et plus lisible » | f2 |
| « L'instruction `with` encadre l'exécution d'un bloc de code grâce à un objet spécial appelé un context manager » | f6 |
| « Un context manager est un objet qui contrôle l'environnement d'un bloc `with` en suivant un protocole précis » | f13 |
| « Ce protocole repose sur deux méthodes spéciales appelées automatiquement par Python : `__enter__()` et `__exit__()` » | f14 |
| « Python évalue d'abord l'expression `open(...)` pour obtenir l'objet fichier, qui joue le rôle de context manager » | f6 |
| « Juste avant d'entrer dans le bloc indenté, Python appelle la méthode `__enter__()` de cet objet » | f7 |
| « La valeur renvoyée par `__enter__()` — ici le fichier prêt à être lu — est rangée dans la variable placée après `as` (`f`) » | f8 |
| « Python exécute ensuite toutes les instructions indentées à l'intérieur du bloc `with` » | f6 |
| « Dès que l'exécution quitte le bloc indenté, Python appelle automatiquement la méthode `__exit__()` » | f7 |
| « Si `__enter__()` s'est déroulée sans erreur, Python garantit que `__exit__()` sera toujours appelée à la sortie du bloc » | f7 |
| « Si le bloc se termine normalement, sans aucune erreur, Python passe trois valeurs `None` à `__exit__()` » | f9 |
| « Si une exception interrompt le bloc, Python passe à `__exit__()` trois informations sur cette erreur » | f9 |
| « Ensuite, comme `__exit__()` d'un fichier renvoie une valeur fausse, Python relance l'exception normalement » | f10 |
| « Dès que l'indentation revient à gauche après le second bloc `with`, `f.closed` vaut `True` » | f1, f5 |
| « La sortie confirme que `file_ref.closed` vaut `True` même si la division par zéro a coupé le bloc en plein vol » | f1 |
| « Python autorise à la place d'ouvrir plusieurs context managers dans une même instruction `with`, séparés par des virgules » | f11 |
| « En interne, Python les traite exactement comme des blocs `with` imbriqués » | f11 |
| « Depuis Python 3.10, tu peux entourer ces ouvertures de parenthèses pour les répartir proprement sur plusieurs lignes » | f12 |
| « Si tu essaies de lire ou d'écrire sur la variable `f` après la sortie du bloc `with`, Python lève une exception `ValueError` » | f5 |
