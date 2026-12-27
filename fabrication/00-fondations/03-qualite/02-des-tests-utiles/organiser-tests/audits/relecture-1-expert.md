# Relecture expert : leçon 2.7 `organiser-tests` (27 décembre 2026)

**Verdict : aucun bloquant, 4 importants, 9 mineurs.** Toutes les sorties montrées sont confirmées, sauf les durées, qui varient. Fichier relu : `fabrication/00-fondations/03-qualite/02-des-tests-utiles/organiser-tests/lecon.mdx` (« L. » = ligne). Je n'ai modifié aucun fichier du dépôt. Mes essais sont dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch2/exp-organiser/` (`p/`, `strict/`, `dep/`).

## Bloquant

Aucun.

## Important

**1. L. 259-261 : le contrôle proposé ne détecte pas la dépendance décrite.**
- Le texte dit que « chaque test peut tourner seul », puis conseille « En cas de doute, lance un fichier seul ». Un test qui dépend du précédent dans le même fichier passe ce contrôle.
- Preuve (`dep/test_dep.py`) : `test_write` écrit `day.txt` et `test_read` le lit. Le fichier seul donne `2 passed`. `test_dep.py::test_read` seul, sans `day.txt`, donne `FileNotFoundError`, `1 failed`.
- Texte proposé, L. 261 : « En cas de doute, lance un fichier seul : ». Après le bloc : « Deux tests du même fichier peuvent aussi dépendre l'un de l'autre. Pour le savoir, lance un seul test, avec son node id (leçon 1.3). »

**2. L. 308 : « Le mode strict transforme quatre oublis discrets en erreurs » est inexact.**
- Relevé avec `strict = true` :

| Cas | Sans strict | Avec strict | Code |
| --- | --- | --- | --- |
| `xfail` qui réussit | `1 xpassed`, code 0 | **`F`**, `[XPASS(strict)] bug connu`, `1 failed` | 1 |
| identifiants en double, `[(500, 50), (500, 50)]` | renommés sans bruit `500-50_0` et `500-50_1`, `2 passed` | erreur de collecte, `Duplicate parametrization IDs detected, but strict_parametrization_ids is set.` | 2 |
| marqueur non déclaré | `1 passed, 1 warning` | erreur de collecte, `'slow' not found in …` | 2 |
| réglage inconnu | avertissement | `ERROR: Unknown config option`, aucun test lancé | 4 |

- Le `xfail` réussi est donc un **échec**, pas une erreur. Le chapitre 1 (1.3) et la leçon 2.5 enseignent cette différence. Ce n'est pas non plus un « oubli ».
- Texte proposé : « Le mode strict rend rouges quatre problèmes discrets[^pytest-reference]. Tu en connais deux : le marqueur non déclaré, et le test `xfail` qui réussit. Plus besoin d'écrire `strict=True` sur chacun. Les deux autres sont un réglage mal écrit dans `pytest.toml`, et deux cas de `parametrize` avec le même identifiant, par exemple une ligne copiée deux fois. »
- Ajouter ces deux relevés à `audits/releves/`.

**3. L. 359 : « `pytest.toml` n'y change rien » est faux en général.**
- Preuve : j'ai ajouté `pythonpath = ["."]` au même fichier et relancé depuis `tests/`. Tout passe (`14 passed`). La page déjà citée le documente : « Sets list of directories that should be added to the python search path » (`fabrication/pages/e95c7350c7fe37b6.txt`, l. 7430).
- Texte proposé : « Les trois réglages de ton `pytest.toml` n'y changent rien, même si pytest trouve le fichier. »

**4. L. 373 et 375 : scénario impossible dans l'ordre des gestes (défaut 26).**
- L. 343 fait supprimer ou corriger `test_draft.py`. Ensuite, L. 373 dit que sans le mode strict pytest « relance le brouillon ».
- Preuve : après suppression du brouillon, `testpath` sans `strict` donne `14 passed, 1 warning`. `["test"]` donne aussi `14 passed, 1 warning`. Rien ne montre que le réglage est ignoré, sauf l'avertissement.
- Texte proposé, L. 373 : « Sans lui, pytest donne un simple avertissement, ignore la ligne et cherche dans tout le dossier. »
- Ajout proposé, L. 375 : « pytest cherche alors partout. Tes tests peuvent rester verts : lis cet avertissement. »

## Mineur

**5. L. 310 : condition perdue (défaut 2).** La source dit « only enable strict mode if you use a pinned/locked version of pytest, **or if you want to proactively adopt new strictness options** ». La leçon ne garde que la première branche. Proposé : « La documentation le conseille donc seulement si la version de pytest est fixée, ou si tu acceptes ces futurs contrôles[^pytest-pratiques]. Dans cette formation, la version est fixée. » (`outils/requirements.txt` : `pytest==9.0.3`, vérifié.)

**6. L. 312 contre L. 90.** La règle 3 demande l'ordre « cas normaux, cas limites, erreurs ». L'exemple 3 ajoute pourtant un cas normal **à la fin**, après le test d'erreur. Proposé : faire coller le test « juste avant `@pytest.mark.parametrize("amount", [499, 500_001])` » et changer le titre du bloc. Sinon, ajouter : « Ce test porte sur toute la grille : range-le à part, à la fin. »

**7. L. 335-345.** Awa demande cinq étapes et n'en voit que deux, sans explication. Proposé, L. 345 : « Tu n'en vois que deux : pytest cache celles de moins de 0,005 seconde. Sur ton PC, ce nombre peut changer. »

**8. L. 253 : « un ordre de grandeur […] est de 80 % ».** La source décrit un objectif : « we **tend to aim** to have a mix of around 80% ». Proposé : « Google vise, comme ordre de grandeur « très approximatif », environ 80 % de tests unitaires[^google-tests]. »

**9. L. 271.** « Quarante tests utiles valent mieux que cent. » Il manque le second terme : « …que cent tests inutiles ». La phrase suivante vient de Vocke (f24) sans renvoi. Ajouter `[^vocke-pyramide]` après « prend du temps ».

**10. L. 274.** `MIN_FEE == 50` est notre exemple, pas celui de Vocke, qui parle de *getters* et *setters*. Le renvoi doit suivre la règle, pas l'exemple (défaut 1). Awa peut aussi craindre de ne plus protéger le minimum. Proposé : « **du code sans calcul ni condition**[^vocke-pyramide]. Un test `assert MIN_FEE == 50` recopie le code. Le cas 500 → 50 de `test_fees.py` vérifie déjà ce minimum, par son effet. »

**11. L. 351-356.** Depuis `tests/`, la vraie sortie contient **trois** erreurs. La première est `No module named 'day_report'`, pas `'fees'`. Proposé : « Tu vois trois erreurs de ce genre, une par fichier de tests. Extrait relevé le 27 décembre 2026 : »

**12. L. 214 : « c'est obligatoire ».** C'est vrai ici (`import file mismatch` reproduit). La page donne pourtant un contournement, des fichiers `__init__.py`, qui marche dans mon essai (`2 passed`). Atténuation facultative : « c'est obligatoire dans un projet rangé comme le tien ».

**13. Longueur et glossaire.**
- Mon comptage donne environ 1 900 mots de prose, au plafond des règles du chapitre (1 900 ; limite du guide 2 000). Les ajouts 1, 7 et 11 demandent une petite coupe, par exemple L. 279 « Trois lignes de plus le rendent très utile ».
- « test d'intégration » est absent de `docs/glossaire.md`. L'entrée proposée au journal (catégorie B) est juste et reste à intégrer.
- Les autres termes signalés par `tableau-faits.md` sont de simples mises en relief.

## Vérifié et conforme

- **Schéma :** la dernière ligne de légende n'est **pas** coupée. Le texte est à y = 559 pour un `viewBox` de 600. Rendu à 360 px entier et lisible (19 px × 0,75 = 14,25 px). Flèches, légende, texte alternatif et leçon concordent.
- **Exemples, dans l'ordre :** 11 réussis ; 1 échec et 10 réussis (`KeyError: 'amount'`) ; retour à 11 ; `1 passed` pour le fichier seul ; 1 échec et 11 réussis avec le brouillon ; 11 avec `pytest.toml` ; 12 avec `--durations=5`.
- **`slow` :** le mode strict exige bien sa déclaration (erreur de collecte sinon). Une fois déclaré, `-m "not slow"` écarte un test.
- **Mini-exercice 2 :** `14 passed`, puis les deux tests deviennent rouges avec `True`. **Mini-exercice 1 :** une seule réponse défendable par cas.
- **Citations :** les 26 de `sources.yaml` sont présentes mot pour mot dans `fabrication/pages/`.
- **Code repris :** `fees.py` et `transfers_file.py` sont identiques à ceux des leçons 1.3 et 2.2.
- **Contrôles :** `sources.py` donne 0 bloquant et 9 alertes ; celles que j'ai lues portent sur des sorties ou des exemples. `contenu.py` ne signale que le front matter et les sections de chapitre absents, ce qui est normal avant assemblage, et 2 `<Erreur>` sur 3 attendues par chapitre.
- **Sécurité, licences, périmètre :** ni commande dangereuse, ni téléchargement, ni donnée réelle, ni copie détectée. Aucun empiètement sur `src/`, `pyproject.toml`, la CI ou `importlib`.

## Non vérifié

- Le comportement sous Ubuntu/WSL : tout a été rejoué sous macOS (Python 3.14.8, pytest 9.0.3).
- L'environnement de relevé contient pytest-cov (ligne `plugins:`), sans effet sur les extraits montrés.
- Le rendu de la leçon et du schéma dans la plateforme : je n'ai regardé que le SVG seul.
- La licence exacte des pages de Fowler et de Vocke (doute déjà noté au journal), et l'état en ligne actuel des pages : j'ai contrôlé les copies locales seulement.
