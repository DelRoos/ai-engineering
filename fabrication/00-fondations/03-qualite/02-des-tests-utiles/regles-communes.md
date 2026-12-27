# Règles communes du chapitre 2 « Des tests utiles » (0.3)

Décidées par l'intégrateur le 27 décembre 2026. Tout le code et toutes les sorties citées ici ont été
exécutés ce jour avec Python 3.14.8, pytest 9.0.3, pytest-cov 7.1.0 et coverage 7.18.1. Chaque fait sur
un outil cite la page lue (identifiant dans `fabrication/pages/`) : relis-la et recopie toi-même la citation.

**Lis aussi** `../01-tester-avec-pytest/regles-communes.md` : ses parties « Relevés et sources », « Gestes
d'Awa », « Rythme » et « Ajouts en cours de chapitre » valent ici, sauf ce que ce fichier change.
Lis le chapitre 1 assemblé (`00-fondations/03-qualite/cours/01-tester-avec-pytest.mdx`) au moins pour les
notions dont tu te sers : tout ce qu'il enseigne est acquis.

## Relevés et sources

1. Doc de pytest : `https://docs.pytest.org/en/9.0.x/…`, jamais `/stable/`. Pages lues :
   `how-to/tmp_path.html` (80be2f442d7e8334), `how-to/capture-stdout-stderr.html` (d808c0660953e8c9),
   `how-to/monkeypatch.html` (cd122e6523d585d4), `how-to/mark.html` (e6da438dd375cd89),
   `how-to/skipping.html` (4d1690fb530dbeaa), `how-to/doctest.html` (7e588819f09a5beb),
   `reference/customize.html` (68e639d772f0214c), `explanation/goodpractices.html` (acb4b9dbe413a9e0),
   `example/markers.html`. pytest-cov 7.1.0 : `config.html` (4619796c34a9256a), `reporting.html`
   (3ab2c0fdad67e842). coverage 7.18.1 : `branch.html` (fd0325f256b56680), `excluding.html`. Python 3.14 :
   `library/doctest.html` (fd04de80fc1e7a01), `library/unittest.mock.html`. Martin Fowler :
   `TestCoverage` (fa9ee67e879065fd), `TestDrivenDevelopment` (d89d160ac4ae7df4) ; tous droits réservés :
   cite-les et résume-les, ne les traduis pas en entier.
2. Relevés avec `/private/tmp/claude-501/s/905996829603/scratchpad/v314/bin/python`, dans
   `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/<notion>/`, avec `COLUMNS=80 NO_COLOR=1
   PYTHONDONTWRITEBYTECODE=1` et `</dev/null`. Mes essais, à refaire : `…/scratchpad/ch2/ess/`.
   Deux ou trois commandes à la fois au plus : d'autres agents travaillent sur la même machine.
3. Dans une sortie avec un chemin ou `platform darwin` : montre un extrait qui l'évite, ou remplace-le par
   l'équivalent Ubuntu (`/home/awa/…`, `/tmp/pytest-of-awa/pytest-0/…`, `platform linux`) et dis-le
   (« système et dossier adaptés à Ubuntu »), ici et au journal. Depuis pytest-cov, l'en-tête a une ligne `plugins: cov-7.1.0`.

## Gestes d'Awa

4. **Préparation, identique dans les 8 leçons** (corrigé d'après Awa : elle saute les paragraphes répétés) :

   > Comme au début de chaque leçon, active le `.venv` dans ton terminal Ubuntu et crée un dossier neuf. S'il existe déjà, choisis un autre nom, dans `mkdir` **et** dans `cd`.
   >
   > ```bash
   > source ~/projets/ai-engineering/.venv/bin/activate
   > mkdir ~/frais-<id-de-la-notion>
   > cd ~/frais-<id-de-la-notion>
   > code .
   > ```
   >
   > Crée les fichiers de la leçon dans ce dossier et enregistre-les avant chaque lancement. Lance les commandes dans ce même terminal. Si tu lis `Command 'python' not found` ou `No module named pytest`, n'installe rien : relance la commande `source`.

5. Chaque leçon est autonome et redonne ses fichiers en entier. Pour `fees.py`, écris : « Crée d'abord
   `fees.py`, le même qu'en leçon 1.3, avec sa grille inventée. » S'il change, dis quelle ligne **avant** le code.
6. **pytest-cov n'est pas installé** : seule la leçon `couverture` l'installe, avec
   `python -m pip install pytest-cov==7.1.0`, dans le `.venv` activé. Téléchargement ≈ 290 Ko sous Linux
   (coverage 267 Ko + pytest-cov 23 Ko, relevé le 27 décembre 2026), une seule fois. Aucune autre leçon ne l'exige.
7. **Fichier de configuration** : `pytest.toml` (nouveau en 9.0, valeurs TOML, `68e639d772f0214c`), présenté
   par `marqueurs`, repris par `organiser-tests`. Aucune autre leçon n'en crée. Pas de `pyproject.toml` (chapitre 9).
8. Code et tests dans le même dossier, sauf `organiser-tests` (dossier `tests/`, déjà vu en leçon 1.7).
9. Pas d'assistant IA, pas de réseau dans les exemples lancés, pas de `rm -r`.
10. Aucun bloc `<Vocabulaire>` dans les leçons (le cadre s'en charge). « pytest » toujours en minuscules.
    Renvois entre leçons : « leçon 2.4 », ou le titre.

## Le code du fil rouge

`fees.py` est la **version B** du chapitre 1 (entiers, limites 500 à 500 000, 50 FCFA au minimum), à
reprendre tel quel. Rappels : 20 000 → 220 ; 7 000 → 77 ; 1 000 → 50 ; 499 → `ValueError`.
Mireille développe ; clients variés (Salif : seulement les 21 000 FCFA). « Awa » est la lectrice, jamais un personnage.
Commentaires en français, noms en anglais, montants `20_000`.

## Périmètres (n'empiète pas : renvoie en une phrase)

| Leçon | Contient | Ne contient pas |
| --- | --- | --- |
| 2.1 `couverture` | Problème : quelles lignes aucun test ne lance ? Installer pytest-cov ; `--cov=fees`, lire `Stmts`, `Miss`, `Cover` ; `--cov-report=term-missing` (`Missing 12` : le `raise`), ajouter le test, 100 % ; **un code faux à 100 %** : la version A du chapitre 1 avec un seul test à 20 000 (relevé : 100 %, or 21 000 donne 232) ; donc un outil pour trouver l'oubli, pas une note (Fowler) ; branches : `--cov-branch` sur `discount.py` (un `if` sans `else` : 100 % puis 83 %, `6->8`) ; seuil `--cov-fail-under=80`, code de sortie 1 (l'exercice clé demande 80 %) ; `.coverage` créé, à mettre dans `.gitignore` ; piège : `--cov test_fees.py` prend le fichier pour la source à mesurer (écris toujours `--cov=nom`) ; `--cov=fee` : `No data was collected` ; `--cov-report=html` en une phrase ou deux | `# pragma: no cover` : une phrase au plus ; configuration ; CI (chapitre 9) |
| 2.2 `tester-fichiers` | Problème : le test lit un vrai fichier du guichet, ou laisse des fichiers traîner ; `tmp_path` (fixture fournie par pytest, dossier neuf par test, objet `Path`) ; module `transfers_file.py` : `read_transfers(path)` (CSV, `csv.DictReader`) et `write_summary(path, transfers)` ; préparer un fichier puis lire ; faire écrire puis relire ; cas limites : en-tête seul, fichier absent (`FileNotFoundError`), montant illisible (`ValueError`), accents et `encoding="utf-8"` ; la fonction reçoit le chemin au lieu de l'écrire en dur (condition pour la tester) ; où sont ces dossiers, combien pytest en garde (3 derniers lancements) ; lien avec le `yield` et `unlink` de la leçon 1.6 : `tmp_path` évite ce nettoyage | `capsys` (2.3), `monkeypatch.chdir` (2.4, une phrase au plus), `tmp_path_factory` (une phrase au plus) |
| 2.3 `capsys` | Problème : `show_fee` affiche au lieu de renvoyer, `assert show_fee(…) == …` donne `None` ; `capsys.readouterr()`, `.out` et `.err` ; le `\n` final de `print` ; `readouterr` vide ce qui est lu (deux appels) ; erreurs vers `sys.stderr` (redirections vues en 0.2) ; `in` ou comparaison entière ; ce que pytest capture tout seul et montre à l'échec (`Captured stdout call`), option `-s` ; séparer calcul et affichage pour tester moins d'affichage ; module `counter.py` | `input()` et dates (2.4), logging (chapitre 3), `capfd` (une phrase au plus) |
| 2.4 `monkeypatch` | Problème : le résultat dépend du jour ; `promo.py` : le dimanche, frais divisés par deux (promotion inventée), `get_today()` isolée ; `monkeypatch.setattr(promo, "get_today", lambda: date(2026, 12, 27))` (dimanche) et 28 (lundi) ; annulé à la fin du test ; **double de test** (*test double*, *mock*) ; `setenv`/`delenv` ; remplacer `input` (`"builtins.input"`) si la place le permet ; pièges relevés : remplacer là où le nom est **utilisé** (`from promo import get_today` dans `kiosk.py` : il faut viser `kiosk`), donner une valeur au lieu d'une fonction (`'datetime.date' object is not callable`), faute dans le nom (`AttributeError`), `date.today` ne se remplace pas (`cannot set 'today' attribute of immutable type`), d'où `get_today` ; trop remplacer : on ne teste plus rien ; passer la date en paramètre est souvent plus simple | `unittest.mock` : une phrase ; réseau réel ; `tmp_path` |
| 2.5 `marqueurs` | Problème : un test long, un test qui n'a pas de sens ici, un bug connu pas encore réparé ; `skip`, `skipif`, `xfail` avec `reason`, lettres `s`, `x`, `X`, `-ra` ; `xfail` réussi (`XPASS`) passe sans bruit par défaut, `strict=True` le rend rouge ; `raises=` si la place le permet ; marqueur à soi `slow`, `-m "not slow"`, avertissement `PytestUnknownMarkWarning`, enregistrement dans `pytest.toml` (`markers`, `strict_markers`) ; `parametrize` est aussi un marqueur ; danger : sauter un test rouge pour avoir du vert, toujours une raison | autres options de configuration (2.7) ; `usefixtures`, `filterwarnings` |
| 2.6 `doctest` | Problème : l'exemple de la docstring est devenu faux ; docstrings vues en 0.1 ; `>>>` et résultat attendu ; `python -m doctest fees.py` (silence = réussi), `-v`, code de sortie ; échec `Expected` / `Got` ; `python -m pytest --doctest-modules` (par défaut, pytest ne les lance pas : `collected 0 items`) ; montrer une erreur (`Traceback (most recent call last):`, `...`) ; comparaison de **texte** : guillemets `["B"]` contre `['B']`, espaces, ensembles et ordre, flottants ; ligne vide, `<BLANKLINE>` ; exemple pour expliquer, pytest pour couvrir les cas | `ELLIPSIS` : deux phrases au plus ; tests dans les README : une phrase ; écrire une bonne docstring (chapitre 5) |
| 2.7 `organiser-tests` | Problème : 40 tests dans un seul fichier, on ne trouve rien, tout est lent ; `tests/` à part, un `test_<module>.py` par module ; noms et ordre dans un fichier, `conftest.py` pour le commun ; test unitaire et **test d'intégration** (deux fichiers : `test_fees.py`, `test_day_report.py`, qui lit un CSV et calcule le total) ; beaucoup de tests rapides, quelques tests d'ensemble ; tests indépendants ; configuration : `testpaths`, `addopts = ["-ra"]`, `strict = true` (`acb4b9dbe413a9e0`) ; lancer depuis la racine : depuis `tests/`, `No module named 'fees'` ; noms uniques (`import file mismatch`, renvoi à la leçon 1.7) ; `--durations=5` ; quoi ne pas tester (une bibliothèque, un détail interne) | disposition `src/` et `pyproject.toml` (chapitre 9), CI, `importlib` |
| 2.8 `tdd` | Problème : un test écrit après le code recopie souvent ce que fait le code ; nouvelle règle à programmer : fidélité (inventée), **chaque dixième transfert du mois est gratuit**, `loyalty.py`, `compute_loyal_fee(amount, rank)` (`rank` : 1 pour le premier) ; liste de cas d'abord ; **rouge, vert, refactoriser** en 3 tours joués en vrai : 1) rang 1 → frais normaux ; 2) rang 10 → 0 ; 3) rang 20 → 0 (oblige à remplacer `rank == 10` par un reste de division) ; rang 0 → `ValueError` en mini-exercice ; voir chaque test échouer **pour la bonne raison** (`ImportError` contre résultat faux) ; code minimal ; refactoriser : tests verts avant et après ; quand ce n'est pas utile (essai jetable, on ne connaît pas encore la règle) ; corriger un bug en TDD : test d'abord | refactoriser en détail (chapitre 8) ; débat historique |

## Glossaire (chacun proposé par **une seule** leçon)

couverture de tests (A dans la fiche : *coverage*), couverture des branches (2.1) ; `tmp_path` (2.2) ; `capsys` (2.3) ;
`monkeypatch`, double de test (*mock*) (2.4) ; marqueur (*marker*), `skip`, `xfail` (2.5) ; doctest (2.6) ;
test d'intégration (2.7) ; TDD (2.8) ; « refactoriser » est au chapitre 8 : la 2.8 l'explique en une phrase et propose
l'entrée. Regarde d'abord si le terme existe déjà.

## Rythme

Premier jet à 1 600 ou 1 750 mots, jamais plus de 1 900 à la fin. Relis la liste de défauts de `redaction.md`,
surtout 29 à 31. Journal : Recherche, Plan, Rédaction, table des affirmations, « Glossaire proposé ».

## Ajouts en cours de chapitre

- `transfers_file.py` : la version de référence est celle de la leçon 2.2 (`read_transfers` avec une boucle), fichier `day.csv`, colonnes `client,amount`. La leçon 2.7 la reprend telle quelle.
- Noms déjà pris : `counter.py`, `day_total.py`, `test_quiz.py`, `test_format.py` (2.3) ; `refusals.py` (2.2).
- Doc de Python : pages `/3.14/`, pas `/3/` (déjà la 3.15).
- Noms déjà pris : `old_fees.py`, `discount.py`, `withdrawal.py`, `test_no_assert.py` (2.1) ; `promo.py`, `agency.py`, `kiosk.py`, `clock.py`, `opening.py`, `test_ask.py` (2.4) ; `desk.py` (2.5).
- `mock` est en catégorie A : « un **mock** (en français : double de test) ». Marqueur (de test) est en B.
- `-ra` est expliqué en 2.5 ; `strict_markers` ne surveille pas `-m` sur la ligne de commande.
- Un relevé fait un dimanche (27 décembre 2026) peut être différent un autre jour : fixe toujours la date.

## Noms pris par les leçons 2.6 à 2.8

- 2.6 : `clients.py` ; Moussa, collègue de Mireille.
- 2.7 : `day_report.py`, `client_report.py`, `test_draft.py`, fixture `day_file`.
- 2.8 : `loyalty.py`, `test_loyalty.py`.
