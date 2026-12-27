# Exercice 0.3-ex08 — Remplacer la date du jour

Dossier : `00-fondations/03-qualite/exercices/08-remplacer-la-date/` ; objectif O1 ; difficulté 1.
Rédigé le 27 décembre 2026. Leçon entraînée : `monkeypatch` (2.4). Aucun réseau, aucune dépendance nouvelle.

## Choix

- `fines.py`, donné et juste : `get_today()` et `compute_fine(due_date)`. Règle fictive, bibliothèque de
  quartier à Lubumbashi : 2 jours de tolérance inclus, puis 200 FC par jour (tous comptés), 5 000 FC au plus.
- Quatre tests à écrire, noms fixés, chacun jugé séparément. Les imports sont à écrire, l'énoncé dit lesquels.
- Un seul module : le piège de `from … import get_today` (viser le module qui utilise le nom) reste dans la leçon.
- La question finale, non notée, rappelle qu'un paramètre est souvent plus simple.

## Prouver qu'un test ne dépend pas du vrai jour

`tests/fausse_horloge.py` est un plugin pytest, copié dans le dossier de travail et chargé par `PYTEST_PLUGINS`
(donc sans toucher à un éventuel `conftest.py`). Il remplace `datetime.date` et `datetime.datetime` par des
sous-classes dont `today()` et `now()` donnent le jour écrit dans `jour.txt`. L'horloge du PC ne bouge pas.

1. Les tests tournent sur le code juste en 2009 et en 2071. Un test est refusé si son état ou son erreur change.
2. Un test qui lance la vraie `get_today` est noté et refusé, même s'il est vert aux deux dates : l'énoncé
   demande le remplacement.
3. Un test qui laisse `fines.py` modifié (`fines.get_today = …`) est noté et refusé. Le plugin remet le module en
   état, pour juger les tests suivants à part.

Le plan prévoyait une copie du module où `get_today` renvoie une date choisie. Cela ne voit pas
`lambda: date.today()` écrit dans le test ; le plugin le voit.

## Une seule version fausse

`versions/wrong.py` fait une erreur différente selon le test en cours (`PYTEST_CURRENT_TEST`) : avance payée,
dernier jour de tolérance payé, tolérance retirée du calcul, pas de maximum. Même précision que quatre versions,
en un lancement. Total : trois pytest imbriqués, deux à la fois au plus. La première forme (six lancements)
durait 14,3 s.

## Variantes jouées (copies temporaires, `check.py`)

- Acceptées (6) : `"fines.get_today"` en un texte avec une fonction `def` et `from fines import compute_fine` ;
  fixture qui choisit le jour ; `parametrize` dans une classe ; `unittest.mock.patch.object` ; `today = date.today()`
  figé, puis `timedelta` ; remplacement de `date` dans `fines`.
- Refusées (21) : sans remplacement (dates fixes, ou relatives à `date.today()`) ; remplacement après l'appel ;
  `lambda: date.today()` ; `datetime.now().date()` ; date au lieu d'une fonction ; faute dans le nom ; `compute_fine`
  remplacée ; affectation à la main, dans le test ou en haut du fichier ; sans `assert` ; import ou paramètre oublié ;
  syntaxe ; test renommé ; `skip` ; mauvais calcul ; 1 jour au lieu de 2 ; 25 jours tout juste ; retard au maximum
  pour le troisième test ; livre rendu le jour prévu pour le premier.

Après la retouche des messages, 9 variantes rejouées : 3 justes et 6 fausses. Les autres ne l'ont pas été.

## Contrôles

- `check.py --cible solution` : vert, 8 contrôles ; 6,5 s et 9,4 s (charge 34 à 37), 13,4 s (charge 61).
  Pas de mesure sur machine calme.
- Starter : 4 `failed`, 4 `skipped`, aucun `passed`, 3,1 à 3,5 s.
- `ruff check` et `ruff format --check` : verts.
- Fuite, messages d'`assert`, secrets, documentation (fonctions de `check.py` appelées seules) : 0 constat.
- Mutants de `solution/test_fines.py`, joués en mémoire contre `correct.py` et `wrong.py` : 26 sur 32 repérés.
  Les 6 autres sont équivalents : la date bouge, mais le livre reste en avance (4) ou l'amende reste au maximum (2).
- **`check.py --production` : non lancé**, à la demande de l'intégrateur. Mémoire non mesurée.

## Limites

- `time.time()` et `time.localtime()` ne sont pas remplacés : un test qui les lit n'est pas repéré à coup sûr.
- Un remplacement de portée `module` ou `session`, juste mais jamais enseigné, serait refusé (« pas remis »).
- `lambda: date.today()` avec une date prévue relative est accepté : même résultat chaque jour, sauf si minuit
  passe pendant le test.
