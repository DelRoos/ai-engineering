# Exercice 0.3-ex12 — Garder une trace

Dossier : `00-fondations/03-qualite/exercices/12-garder-une-trace/` ; objectif O3 (fiche : ex11 à ex13) ; difficulté 1.
Rédigé le 27 décembre 2026. Leçon entraînée : `logging` (3.4). Aucun réseau, aucune dépendance.

## Choix

- Station de pompage à Lomé, règles et données inventées (numéros en `00000…`). Le starter plante au troisième relevé.
- Différences avec le mini-exercice 2 de la leçon : le programme s'arrête, il faut le `try/except` ; le niveau se
  choisit d'après un tableau de situations ; deux modules, un seul réglage ; fichier absent (`CRITICAL`) ;
  un journal existant à lire.
- `old_night.txt` : autre programme, pour ne pas donner les niveaux de la partie 2. Deux nuits, pour obliger à lire la
  date. Produit par un vrai script `logging` (dossier d'essai), avec des dates choisies et un chemin adapté.
- Le téléphone et le code ne servent à rien dans le journal : la bonne réponse est de ne pas les écrire.
  Un téléphone masqué est accepté ; l'énoncé fixe deux chiffres au plus, le contrôle refuse à partir de quatre de suite.
- `%%` n'est pas dans la leçon : l'énoncé et un indice l'expliquent.

## Contrôle

`tests/observer.py` lance le code dans un Python à part : `logging` repart de zéro à chaque fois. Il note les messages
acceptés avec `setLogRecordFactory`, et compte les appels à `basicConfig` (ceux de `logging.info` aussi).
Trois lancements, aucun pytest imbriqué : `plan_pumping` seule au seuil `DEBUG`, le programme, le programme sans CSV.
Jugés : niveaux par réservoir, traceback, noms des loggers, fichier, seuil, heure/niveau/nom sur chaque ligne, début,
fin avec total, données privées, `print` restants. Seuls le nom du réservoir et le total sont cherchés dans les messages.
L'heure est reconnue à sa forme, jamais comparée.

## Variantes jouées (copies temporaires ; `variantes.py` du dossier d'essai)

- Justes, 11 acceptées : `exc_info=True` et autre format ; `except Exception as error` ; f-strings, nom de logger fixe et
  téléphone masqué ; `FileHandler` à la main ; `basicConfig` dans `main` ou en haut de `night_run.py` ; `raise` ou
  `SystemExit` après `critical` ; `print` du total ; chemin complet ; `traceback.format_exc()` ; sans `continue`.
- Fausses, 49 refusées : niveaux (6), traceback ou réservoir absent (3), détail absent ou tardif, téléphone, code,
  dictionnaire entier, `print`, `logging.info`, `getLogger()`, réglage absent, tardif, en double ou dans `pumping.py`, seuil,
  format (4), nom du fichier, `%s`, début et fin (5), fichier absent (3), `return` dans la boucle, `try` mal placé,
  bornes et constantes (7), lecture vide, `main` vide, mauvaise nuit, syntaxe.
- Les 60 sont conformes avec Python 3.12.16. Avec 3.15.0 (première série, 51 variantes), un écart : une variante juste
  était refusée, car le chemin temporaire du traceback contenait quatre chiffres d'un téléphone. Corrigé ; la série
  n'a pas été rejouée en entier avec 3.15.

## Mesures

- `check.py --cible solution` : 13 réussis, 5,1 et 5,7 s (charge 21 à 26). Pas de mesure machine calme.
- Starter : 5 `failed`, 8 `skipped`, aucun `passed`, 2,7 s. `ruff check` et `ruff format --check` : verts.
- **`check.py --production` : non lancé**, à la demande de l'intégrateur. Mémoire non mesurée. Énoncé non essayé sous Ubuntu.

## Limites

- Un `readings.csv` donné par un chemin complet ferait lire les relevés de l'apprenante, pas ceux du contrôle.
- L'encodage oublié dans `basicConfig` n'est pas repéré.
- Les réponses de la partie 1 sont fixes : elles prouvent la lecture, pas la méthode.
