# Règles communes du chapitre 1 « Tester avec pytest » (0.3)

Décidées par l'intégrateur le 27 décembre 2026. Tout le code et tous les chiffres ci-dessous ont été
exécutés ce jour avec Python 3.14.8 et pytest 9.0.3. Chaque fait sur pytest cite la page lue
(identifiant dans `fabrication/pages/`) ; relis la page et recopie toi-même la citation.

## Relevés et sources

1. **Doc de la bonne version** : la formation installe `pytest==9.0.3` (`outils/requirements.txt`),
   pas la dernière. Cite `https://docs.pytest.org/en/9.0.x/…`, jamais `/en/stable/`. Déjà lues :
   `getting-started.html` (424d7e4b29b2ae7b), `how-to/usage.html` (7872ea93a98c2e94),
   `how-to/assert.html` (c2e590df3f37f1a7), `how-to/fixtures.html` (b8c5fc8b830fa15b),
   `how-to/parametrize.html` (e0433d0a237f2279), `how-to/failures.html` (b61be5267f100465),
   `how-to/output.html` (7504ccb617977f83), `reference/fixtures.html` (3bb08888e0f93dc5),
   `reference/exit-codes.html` (76114d01c06b8784), `explanation/anatomy.html` (0ed6715883c19521),
   `explanation/fixtures.html` (1e6ff9e2e5c11518), `explanation/goodpractices.html`
   (acb4b9dbe413a9e0), `explanation/pythonpath.html` (5fadc2519d8ba2ed). Le titre gardé par l'outil
   est pollué par le menu : cite seulement le vrai titre (« How to use fixtures »). Licence : MIT.
2. **Python des relevés** : `/private/tmp/claude-501/s/905996829603/scratchpad/v314/bin/python`
   (3.14.8, pytest 9.0.3). Travaille dans
   `/private/tmp/claude-501/s/905996829603/scratchpad/ch1/<id-de-la-notion>/`, avec `COLUMNS=80`, `</dev/null`
   et `NO_COLOR=1`. Garde les relevés montrés dans `audits/releves/` de ta leçon.
3. **Aucun chemin réel** (`/Users/…`, `/private/tmp/…`) ni `platform darwin` dans la leçon. Montre un
   extrait qui commence à `collected …`, et annonce-le comme extrait. Seule la leçon 2 explique
   l'en-tête : `platform linux`, `rootdir: /home/awa/frais-premier-test` ; elle dit que ces lignes
   changent d'un PC à l'autre, et le journal dit ce qui a été remplacé. Les durées (`in 0.03s`) changent aussi.
4. Sorties datées : « sortie relevée le 27 décembre 2026 ».
5. **Blocs `python`** : `contenu.py --executer` lance chaque bloc seul. Un fichier de tests ou un
   fichier qui importe `fees` porte au-dessus `{/* ne pas exécuter : <raison> */}`, et tu relèves sa
   sortie toi-même. Un fichier `fees.py` complet peut être exécuté : il n'affiche rien.

## Gestes d'Awa

6. **Commande unique : `python -m pytest`**, partout. La doc dit que cette forme ajoute le dossier
   courant à `sys.path` (`7872ea93a98c2e94`), et le module 0.2 l'a déjà choisie. Seule la leçon 3
   dit que `pytest` seul existe et la différence.
7. **Environnement** : pytest est déjà installé dans le `.venv` du dépôt de la formation. Rien à
   télécharger. Une leçon commence par : `source ~/projets/ai-engineering/.venv/bin/activate`, puis
   `mkdir ~/frais-<id-de-la-notion>` et `cd ~/frais-<id-de-la-notion>`. Dossier déjà présent : choisir un
   autre nom, jamais `rm -r`. `.venv` non activé : sous Ubuntu, `python` répond `Command 'python' not found, did you
   mean: …` (module 0.0, chapitre 3) ; `No module named pytest` n'apparaît qu'avec `python3` ou un autre
   Python. Cite les deux messages, dis de n'installer rien et de relancer la commande `source`.
   (Corrigé après la relecture expert de la leçon 2.)
8. **Chaque leçon est autonome** : elle donne en entier les fichiers à créer (court rappel de
   `fees.py`), sans supposer les dossiers des leçons précédentes. Code et tests dans le **même
   dossier**, sauf la leçon 7, qui introduit un dossier `tests/`.
9. Pas de configuration (`pytest.toml`, `pyproject.toml`), pas de plugin, pas d'assistant IA.

## Le code du fil rouge (à reprendre tel quel)

Service fictif de mobile money à Yaoundé, sans nom d'opérateur réel. Grille **fictive** : 1,1 % du
montant, arrondi au FCFA supérieur, 50 FCFA au minimum, transferts de 500 à 500 000 FCFA. Dis une
fois que la grille est inventée. Mireille est la développeuse ; clients variés au guichet.
Montants avec séparateur Python `20_000`. Commentaires en français, noms en anglais.

**Version A, avec le bug** (leçons 1 et 2 seulement) :

```python title="fees.py"
"""Calcul des frais de transfert (grille fictive)."""

import math

MIN_FEE = 50
RATE_PERCENT = 1.1


def compute_fee(amount):
    """Renvoie les frais, en FCFA, pour un transfert de amount FCFA."""
    fee = math.ceil(amount * RATE_PERCENT / 100)
    return max(MIN_FEE, fee)
```

Cause : `21_000 * 1.1 / 100` vaut `231.00000000000003` ; `math.ceil` monte à 232 au lieu de 231
(leçon `flottants` du 0.1). Résultats relevés, version A puis bon résultat : 20 000 → 220 et 220 ;
10 000 → 110 et 110 ; 1 000 → 50 et 50 ; **21 000 → 232 et 231** ; **7 000 → 78 et 77** ;
**50 000 → 551 et 550** ; **100 000 → 1 101 et 1 100**. Sur les 1 000 multiples de 500 entre 500 et
500 000, 296 donnent 1 FCFA de trop ; aucun ne donne moins. (Remesure avant d'écrire un chiffre.)

**Version B, corrigée** (fin de la leçon 2 pour le calcul en entiers ; avec le contrôle des limites
à partir de la leçon 3 : « Mireille a ajouté un contrôle des montants ») :

```python title="fees.py"
"""Calcul des frais de transfert (grille fictive)."""

MIN_AMOUNT = 500
MAX_AMOUNT = 500_000
MIN_FEE = 50
RATE_PER_THOUSAND = 11


def compute_fee(amount):
    """Renvoie les frais, en FCFA, pour un transfert de amount FCFA."""
    if amount < MIN_AMOUNT or amount > MAX_AMOUNT:
        raise ValueError(f"montant hors limites : {amount} FCFA")
    # Des entiers seulement : on ajoute 999 pour arrondir au FCFA supérieur.
    fee = (amount * RATE_PER_THOUSAND + 999) // 1000
    return max(MIN_FEE, fee)
```

Limites utiles : 500 → 50 ; 4 545 → 50 ; 4 546 → 51 ; 500 000 → 5 500 ; 499 et 500 001 → `ValueError`.

**Fichier `history.py`** (leçons 6 et 7) :

```python title="history.py"
"""Historique des transferts d'un guichet."""

from fees import compute_fee


def total_fees(transfers):
    """Renvoie la somme des frais des transferts."""
    return sum(compute_fee(transfer["amount"]) for transfer in transfers)


def cancel_transfer(transfers, client):
    """Retire de la liste les transferts du client."""
    transfers[:] = [t for t in transfers if t["client"] != client]
```

Données : `{"client": "Awa", …}` est interdit (Awa est la lectrice) ; prends « Brice » 20_000,
« Fanta » 7_000, « Salif » 1_000 : frais 220 + 77 + 50 = 347.

## Périmètres (à ne pas empiéter : renvoie en une phrase)

| Leçon | Contient | Ne contient pas |
| --- | --- | --- |
| 1 `pourquoi-tester` | Le bug qui coûte cher : la plainte au guichet pour 21 000 ; la vérification à la main de 20 000 qui rassure à tort ; combien de montants sont touchés ; un **test automatique** : entrée, résultat attendu calculé à part, comparaison ; vérifier à la main contre rejouer un script Python simple (`if`/`print`, sans pytest) ; **régression** ; ce qu'un test ne prouve pas ; quand tester ; l'enjeu éthique (de vraies personnes paient) | pytest, `assert` dans un test (2) ; la correction du calcul est annoncée, pas donnée (2) |
| 2 `premier-test` | `test_fees.py`, fonction `test_…`, `assert` (rappel de 0.1), `python -m pytest`, lire l'en-tête, `.`/`F`, le rapport d'échec ligne par ligne (`>`, `E`), arrange / act / assert ; voir le test échouer sur la version A, corriger en version B (sans contrôle des limites), voir vert ; règles de nommage ; `collected 0 items` ou test oublié à cause du nom | options (3) ; choix des cas (4) |
| 3 `lancer-pytest` | `-v`, `-q`, un fichier, `fichier::test`, `-k`, `-x`, `--maxfail`, `--lf`, `--collect-only` si utile ; codes de sortie 0, 1, 5 (et 4 si relevé) ; `pytest` seul et `python -m pytest` ; erreur de collecte (import raté) contre test échoué | marqueurs (chapitre 2), `--cov` (chapitre 2), `--pdb` (chapitre 3) |
| 4 `bons-tests` | Cas normal, **cas limite** (juste avant, sur, juste après : 499/500, 4 545/4 546, 500 000/500 001), cas d'erreur (l'identifier et le lister) ; trouver les cas depuis la règle, pas depuis le code ; résultat attendu calculé à la main ; un comportement par test, noms parlants ; un test qui passe toujours (recopie la formule, ou `assert` oublié) ; vérifier qu'un test peut échouer en cassant le code | comment tester l'erreur : `pytest.raises` (5) ; parametrize (8) |
| 5 `pytest-raises` | `with pytest.raises(ValueError):` ; pourquoi `try/except` à la main est fragile ; `match` (expression régulière, `re.search`, donc `re.escape` pour les caractères spéciaux ; regex vues en 0.1) ; `excinfo.value` ; une seule instruction dans le bloc ; `DID NOT RAISE` ; exception trop large (`Exception`) qui cache un autre bug ; sous-classes acceptées | parametrize (8) |
| 6 `fixtures-parametrize` | **Seulement les fixtures**, malgré l'identifiant : répétition des données, `@pytest.fixture` (décorateurs vus en 0.1), demander par le nom du paramètre, une valeur neuve à chaque test (preuve avec `cancel_transfer`, contre une liste globale partagée), une fixture qui en demande une autre, `yield` pour nettoyer (court), `fixture '…' not found` et oubli du paramètre | `conftest.py` et `scope` (7), `tmp_path` (chapitre 2), parametrize (8) |
| 7 `conftest` | Deux fichiers de tests qui recopient la même fixture ; `tests/conftest.py`, découvert sans import ; portée par dossier, sous-dossier ; redéfinir une fixture ; `python -m pytest --fixtures` si utile ; `scope="module"`/`"session"` et le danger d'une donnée modifiable partagée ; mauvais nom `confest.py` | plugins, configuration, organisation générale des tests (chapitre 2) |
| 8 `parametrize` | Des tests copiés-collés ; `@pytest.mark.parametrize("amount, expected", [...])` ; chaque cas est un test à part (identifiants `[20000-220]`, échec isolé contre une boucle `for` qui s'arrête) ; `pytest.param(..., id="…")` ou `ids=` ; combiner avec une fixture et avec `pytest.raises` ; relancer un seul cas (guillemets autour des crochets dans le shell) ; erreur de nombre de valeurs ; quand ne pas paramétrer | `mark` en général (chapitre 2), empiler deux parametrize : une phrase au plus |

## Glossaire

Existent déjà : pytest, `assert`, `AssertionError`, test, test unitaire (B), décorateur, fonction pure,
edge case (A, en français : cas limite ; défini par la leçon 4).
Termes à proposer, chacun par **une seule** leçon : régression (1), test automatique (1) ; rapport de test
et arrange-act-assert (2) ; collecte (*collection*) et node id (3) ;
`pytest.raises` (5) ; fixture (6) ; `conftest.py`, scope d'une fixture (7) ; `parametrize`, identifiant de test (8).
Une autre leçon peut employer le terme avec une courte explication, sans le redéfinir.
« assertion » et « `assert` » sont en catégorie B et A : garde celles du glossaire.

## Rythme

Premier jet à 1 700 ou 1 800 mots de prose. Rejoue chaque suite de gestes dans un dossier neuf, dans
l'ordre de la leçon, avant de rendre. Journal : parties Recherche, Plan, Rédaction, table des
affirmations, « Glossaire proposé ».

## Ajouts en cours de chapitre

- **Piège des relevés faits par script** : un `.py` modifié dans la même seconde, à taille égale, peut
  être rejoué dans son ancienne version (`.pyc` périmé ; constaté par la leçon 2). Lance avec
  `PYTHONDONTWRITEBYTECODE=1`, ou supprime le `__pycache__` de ton dossier temporaire.
- Page lue en plus : `reference/customize.html` (9.0.x) pour `rootdir` et `.pytest_cache`.
- La leçon 2 crée `receipt.py` dans son mini-exercice 2 : ne réutilise pas ce nom.
- Le client de la plainte des 21 000 FCFA s'appelle **Salif** dans toutes les leçons.
- Un `assert` faux sans pytest montre la ligne en cause puis `AssertionError`, mais pas la valeur obtenue.
- Sorties où la plateforme ou le chemin est adapté : « sortie relevée le … (système et dossier adaptés à Ubuntu) ».
- **Ouvrir le dossier** : après `cd`, chaque leçon ajoute `code .`, dit de créer les fichiers dans ce dossier,
  de les enregistrer, puis de lancer les commandes dans le terminal Ubuntu où `.venv` est activé.
- Dossier déjà présent : changer le nom dans `mkdir` **et** dans `cd`.
- La leçon 1 finit avec la version A et le script `check_fees.py` ; la leçon 2 part de là.
- Les 296 montants faux sont tous des multiples de 1 000 : le résultat exact y est entier.
- Schémas : la plateforme les affiche sur fond clair ; garde des textes foncés sur des cases claires opaques.
- **Récit** : à la leçon 3, le contrôle des montants de Mireille est déjà juste. La leçon 4 raconte donc le
  jour où il a été ajouté, avec sa première version fausse. Les leçons 5 à 8 partent de la version B.
- « Bord » = la frontière **entre** deux familles ; « cas limite » (*edge case*) = la valeur juste à côté.
- Cas à lire sans le taper : le dire. Cas tapé qui casse le code : dire quoi remettre.
- Leçon 8 : la règle de retrait vient du mini-exercice 1 de la leçon 4 ; le dire.
- **Salif** est réservé aux 21 000 FCFA (et à la liste `history.py`, 1 000 FCFA). Pour un autre montant, prends un autre prénom.
- La leçon 3 emploie `ticket.py`, `test_ticket.py` et `build_ticket` (et non `receipt.py`, pris par la leçon 2).
- `--lf` relance les **échecs connus** : un test non relancé garde son état ; il sort de la liste quand il réussit.
- Un `E` dans la progression = erreur pendant la préparation (`ERROR at setup`) ou le nettoyage
  (`ERROR at teardown`) ; il peut venir du code testé si une fixture l'appelle.
- « pytest » s'écrit toujours en minuscules, même en début de phrase.
