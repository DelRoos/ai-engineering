# Journal — 0.3 / organiser-tests

## Recherche — 27 décembre 2026

### Décisions
- pytest 9.0.x : `goodpractices.html` (dossier `tests/`, noms uniques, mode strict), `reference.html` (`testpaths`, `addopts`, les quatre options de `strict`, `--durations`), `pythonpath.html` (dossier courant).
- Test d'intégration : Fowler, « Integration Test » (définition, et mise en garde sur le mot). Répartition et « quoi ne pas tester » : Ham Vocke, « The Practical Test Pyramid ». Indépendance et 80 % : Google, chapitre 11 (page déjà dans le cache).
- Textes de Fowler et de Vocke : tous droits réservés ; ils sont résumés, jamais traduits en entier.

### Écarté
- `explanation/flaky.html` : lue, mais elle parle surtout de tests instables et d'exécution en parallèle.
- web.dev et OpenClassrooms : trouvées par la recherche, non lues ; les sources retenues suffisent.

### Doutes
- La licence de la page de Fowler et de celle de Vocke n'est pas écrite dans le texte gardé ; « tous droits réservés » vient des règles communes.

## Plan — 27 décembre 2026

### Décisions
- L'idée centrale : l'emplacement d'un test est une information. Les réglages viennent après, au service de ce rangement.
- L'exemple 2 est un vrai désaccord entre deux modules (une clé renommée avec son test) : il prouve pourquoi il faut un test d'intégration.
- `strict` est montré par une faute dans `pytest.toml`, car son effet y est visible tout de suite.

### Écarté
- `src/`, `pyproject.toml`, `importlib`, CI : hors périmètre (chapitre 9).
- Sous-dossiers `unit/` et `integration/` : inutiles pour trois modules.
- Le terme « pyramide des tests » : l'idée suffit, et un terme de plus chargerait la leçon.

### Doutes
- aucun

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : Python 3.14.8, pytest 9.0.3, le 27 décembre 2026, sous macOS, dans le dossier temporaire. `COLUMNS=80`, `NO_COLOR=1`, sans fichiers `.pyc`.
- Dans `audits/releves/`, les chemins, le nom d'utilisateur et la plateforme ont été remplacés par leur équivalent Ubuntu. Les extraits de la leçon n'en montrent aucun.
- La leçon a été rejouée depuis ses propres blocs, dans l'ordre et dans un dossier neuf : 11 réussis, 1 échec et 10 réussis, 11, puis 1 échec et 11 réussis avec le brouillon, 11 avec `pytest.toml`, 12, 14.
- « Nadia » remplace « Salif » dans le CSV : Salif est réservé aux 21 000 FCFA et à `history.py`.
- La liste des noms de fichiers créés ici : `day_report.py`, `client_report.py`, `test_draft.py`.

### Écarté
- Montrer la sortie entière depuis `tests/` : trois erreurs de collecte, longues, avec des chemins. Une ligne suffit.
- Relancer les tests dans un ordre au hasard : il faut un plugin.

### Doutes
- La durée de 0,18 s dépend du PC ; la leçon le dit.
- Vocke parle d'un fichier par **classe** ; la règle « un fichier par module » est donc écrite comme notre choix, sans renvoi.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « C'est souvent une bonne idée » (dossier `tests/`) | f1 |
| « Chaque module a son fichier… » | règle de la formation, proche de f2 |
| « C'est obligatoire dans un projet rangé comme le tien » (nom unique) | f3 ; relevé 14 |
| « Sinon, pytest s'arrête sur `import file mismatch` » | relevé 14 |
| « il vérifie que des parties écrites séparément marchent une fois reliées » | f4 |
| « Le mot n'a pas le même sens dans toutes les équipes » | f5 |
| « Certaines le réservent aux tests avec de vrais services… » | f6, f7 |
| « Les dix tests unitaires sont verts » | relevé 02 |
| « Ils disent moins bien où est l'erreur », « Ils coûtent plus cher » | déduction, sans renvoi |
| « beaucoup de petits tests rapides… moins il en faut » | f8, f9 |
| « Google vise… environ 80 % de tests unitaires » | f10 |
| « `test_day_report.py` vérifie seulement ce que les autres ne peuvent pas voir » | f25, écrit comme un conseil |
| « Il ne doit pas compter sur l'ordre des tests » | f11 |
| « Il affiche `1 passed` » | relevé 10 |
| « Chaque test se lit, se corrige et prend du temps » | f24 |
| « du code sans calcul ni condition » | f12 |
| « Vérifie le résultat visible » | f13 |
| « `1 failed, 11 passed` : pytest cherche dans tout le dossier » | relevé 03 |
| « `testpaths` donne les dossiers… » | f14 |
| « `addopts` ajoute des options… » | f15 |
| « `strict = true` active le mode strict, nouveau dans pytest 9.0 » | f16, f26 |
| « Le mode strict rend rouges quatre problèmes discrets » | f17, f18, f19, f20 ; relevés 07, 13, 15 et 16 |
| « Une version future de pytest pourra ajouter… » | f21 |
| « Dans cette formation, la version est fixée » | règle de la formation (`outils/requirements.txt`) |
| « les cinq étapes les plus lentes », « pytest cache celles de moins de 0,005 seconde » | f22 ; relevé 05 |
| « Tu vois trois erreurs de ce genre » | relevé 06 |
| « ajoute le dossier courant aux endroits où Python cherche » | f23 ; relevé 06 |
| « Les trois réglages de ton `pytest.toml` n'y changent rien… » | relevé 06 (`configfile: pytest.toml`) |
| « Le mode strict arrête tout. Sans lui, … cherche dans tout le dossier » | relevés 07, 08 et 17 |
| « `No files were found in testpaths`. pytest cherche alors partout. Tes tests peuvent rester verts » | relevés 09 et 17 |
| Mini-exercice 2 : `14 passed`, puis deux tests rouges | relevés 11 et 12 |

## Corrections — 27 décembre 2026 (relecture expert 1)

### Décisions
- Version d'avant : `brouillons/v1.mdx`. Points 1 à 12 appliqués, aucun refus.
- 1 : le contrôle par fichier est complété par le lancement d'un seul test. 2 : « rend rouges », car un `xfail` réussi est un échec et non une erreur ; relevés 15 et 16 ajoutés. 3 : seuls les trois réglages présents sont visés (`pythonpath` existe, hors périmètre). 4 : les deux cas ne supposent plus le brouillon ; relevé 17 ajouté.
- 5, 8, 9, 10 : conditions et renvois rendus fidèles aux sources. 11 : trois erreurs annoncées. 12 : formulation limitée au projet de la leçon.
- 6 : le test long se colle avant le test des refus, repéré par son `499` ; la ligne entière en code déborderait sur un téléphone. 7 : les étapes cachées sont expliquées.
- 13 : phrase « Trois lignes de plus le rendent très utile » coupée. Deux autres phrases de liaison (introduction, début de la partie `pytest.toml`) sont raccourcies pour rester sous 1 900 mots. Le glossaire revient à l'intégrateur.
- Leçon rejouée depuis ses blocs dans un dossier neuf, avec la nouvelle place du test : mêmes totaux.

### Doutes
- aucun de nouveau

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| test d'intégration (le) | B | *integration test* | Test qui vérifie que plusieurs parties du code, écrites séparément, marchent une fois reliées ; certaines équipes le réservent aux tests avec de vrais services | — | 0.3 |

## Corrections après la relecture élève (27 décembre 2026)

Passages corrigés par la session principale, d'après `../relecture-eleve-chapitre-2.md`. Version précédente : `brouillons/avant-awa.mdx`.
