# Exercice 0.3-ex07 — Tester un fichier et un affichage

Dossier : `00-fondations/03-qualite/exercices/07-tester-un-fichier/` ; objectif O1 ; difficulté 1.
Rédigé le 27 décembre 2026. Leçons entraînées : `tester-fichiers`, `capsys`. Aucun réseau, aucune dépendance.

## Choix

- `readings.py`, donné et juste : relevés du compteur d'un forage à Zinder (règles inventées). Trois fonctions :
  lire un CSV, écrire un bilan, afficher un volume normal (`stdout`) ou une alerte (`stderr`).
- Cinq tests à écrire, noms fixés, chacun jugé **séparément**. Les imports et les fixtures sont à écrire.
- L'accent est demandé dans l'énoncé, car une version fausse lit le fichier en `latin-1`.
- La limite de 40 m3 n'est pas jugée : aucun test de bord n'est demandé (déjà fait en ex02 et ex05).
- `write_report` demande au moins un relevé : la liste vide n'est pas dans la règle, donc pas demandée.

## Versions fausses (4 lancements de pytest : la juste, puis 3 ensemble)

| Test | `wrong_place` | `wrong_value` | `wrong_text` |
| --- | --- | --- | --- |
| lecture | dernier relevé oublié | compteur en texte | accents abîmés |
| compteur illisible | ligne sautée sans erreur | accepté | non jugé |
| bilan | eau pompée fausse | nombre de relevés faux | fichier vide |
| volume normal | part sur `stderr` | mauvais volume | sur les deux sorties |
| alerte | part sur `stdout` | mauvais volume | sur les deux sorties |

## Rien hors de `tmp_path`

`spy.py` prend la place de `readings.py` pendant le lancement juste et note chaque chemin donné aux fonctions.
Un chemin hors du dossier temporaire de ce lancement est refusé, même si le test supprime ensuite le fichier.
Le dossier temporaire est fixé par `PYTEST_DEBUG_TEMPROOT` (lu dans `_pytest/tmpdir.py`) : les pytest imbriqués ne
touchent pas aux dossiers `pytest-of-…` d'Awa.
Limite : un fichier écrit ailleurs par le test lui-même, sans passer par une fonction de `readings.py`, n'est pas vu.

## Variantes jouées (copies temporaires, `check.py`)

- Acceptées (4) : fixture, `in`, trois relevés, volumes 40 et 41 ; classe, `parametrize`, `import readings`, chemin
  en texte, `excinfo` ; `monkeypatch.chdir(tmp_path)` avec un chemin relatif ; test en plus.
- Refusées (26) : chemin relatif ; chemin fixe dans `/tmp` ; `tmp_path` oublié à la lecture ; sans accent ; `len`
  seul ; compteur attendu en texte ; `try/except/pass` ; `exists()` ; une seule ligne du bilan ; `is None` ; `.err`
  ou `.out` non vérifié ; mot sans le nombre ; `\n` oublié ; double lecture ; valeur renvoyée comparée ; fixture
  oubliée ou mal écrite ; imports oubliés (×2) ; syntaxe ; test renommé ; `skip` ; corps vide ; fichier vide ;
  `readings.py` modifié.

Le message « nom inconnu » a été ajouté après cette série : cinq variantes rejouées ensuite, pas les autres.

## Contrôles

- `check.py --cible solution` : 6 réussis ; 5,3 s (charge 13), 9,1 et 12,5 s (charge 70 à 74). Pas de mesure machine calme.
- Starter : 6 échecs, un seul message, aucun test réussi. `ruff check` et `ruff format --check` : verts.
- Fuite de la solution et front matter (fonctions de `check.py` appelées seules) : 0 alerte.
- **`check.py --production` : non lancé**, à la demande de l'intégrateur : mémoire, réponses bidon et mutants non mesurés.
- Sortie citée (`5 failed`) : relevée avec Python 3.14.8, `COLUMNS=80`.

## Limites

- `encoding="utf-8"` est demandé dans l'énoncé, mais son oubli n'est pas repéré sous Linux et macOS.
- `pytest.raises(ValueError)` sans `match` est accepté.
