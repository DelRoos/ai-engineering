## Relecture élève (Awa) du chapitre 1 « Tester avec pytest »

Fichier relu : `00-fondations/03-qualite/cours/01-tester-avec-pytest.mdx`. Dépôt non modifié, `exercices/` non ouvert.

**Limites de ma relecture, à lire d'abord**
- J'ai lu le chapitre par gros blocs, donc les solutions des mini-exercices se sont affichées avec le cours. **Aucun mini-exercice n'a été fait à l'aveugle.** Mes résultats ci-dessous prouvent que les solutions tournent et que le cours suffit à les justifier, pas qu'une débutante les trouve seule.
- J'ai copié les blocs de code par script, sans les retaper. Les erreurs de frappe et d'indentation ne sont pas testées.
- Tout a tourné sur Mac avec le Python 3.14 fourni. `source`, `mkdir ~/…`, `code .`, WSL et VS Code n'ont pas été essayés.
- Je n'ai lu que le texte alternatif des schémas, pas les images.

**Verdict : aucun bloquant.** Toutes les sorties que j'ai rejouées concordent (seuls la plateforme et les durées diffèrent) : les huit leçons, les encadrés d'erreur reproductibles, le refus de zsh, le `confest.py`, `import file mismatch` et les trois scopes.

### Gênants
- **[gênant] L1068**, erreur de collecte. La « Cause » se lit : « Un test **échoué** a tourné, mais une vérification fausse ou une erreur l'a arrêté. Ici, pytest n'a pas pu importer le fichier. » J'ai compris que la cause était un test qui avait tourné, alors qu'aucun n'a tourné. J'ai relu trois fois. Ce qui m'aurait aidée : « D'habitude, un test `FAILED` a tourné, puis une vérification l'a arrêté. `ERROR` est différent : pytest n'a pas pu importer le fichier, donc aucun test n'a tourné. »
- **[gênant] L60 à L3166, longueur totale.** Il y a huit leçons, environ 3 350 lignes, avec toutes les manipulations. J'ai failli arrêter à deux endroits : en arrivant à la leçon 7 (L2322, après fixtures, avec encore scope, deux erreurs et deux exercices), puis à la leçon 8, la plus longue. Ce qui m'aurait aidée : dire au début (L36) qu'on peut faire une ou deux leçons par séance, avec des points d'arrêt.
- **[gênant] Répétitions**, L422-431, L764-775, L1199-1208, L1501-1512, L1888-1903, L2332-2346, L2725-2740. C'est chaque fois le même paragraphe (activer, `mkdir`, « si le dossier existe », `command not found`). `fees.py` est aussi redonné en entier à chaque leçon. Au bout de la quatrième fois je saute, et je risque de sauter la ligne qui change (le `<=` volontaire de L1223). Ce qui m'aurait aidée : un bloc court et identique, et « même `fees.py` qu'avant » avec la seule différence signalée. La reprise à n'importe quelle leçon est annoncée L52, donc c'est un arbitrage.

### Confort
- **[confort] L1176**, variante à trois valeurs. Règle « 10 au plus » codée `x == 10` : « seul 9 montre l'erreur », puis « deux valeurs par bord suffisent ». Or les deux valeurs du bord (10 et 11) la laissent justement passer. J'ai compris le calcul, pas pourquoi deux suffisent. Il manque la raison, par exemple : « un cas normal au milieu de la famille aurait vu cette erreur ».
- **[confort] L998**, « Le total est de 3 tests, pas 6 » alors que la sortie affiche `collected 6 items`. Écrire « 3 tests ont tourné, sur 6 collectés ».
- **[confort] L1015-1016**, « Une seule correction a réparé les deux tests. La ligne `collected 2 items` le montre ». Cette ligne montre que seuls les deux échecs sont relancés. La réparation se voit aux deux `PASSED`.
- **[confort] L1678-1686**, avant l'extrait annoncé, mon écran affiche d'abord un rapport `ValueError: invalid literal…`, puis « During handling of the above exception, another exception occurred ». La phrase anglaise n'est pas expliquée.
- **[confort] L1700-1702**, `as excinfo` et `str(excinfo.value)` apparaissent dans le code avant leur explication (L1727). Une ligne « expliqué juste après » suffirait.
- **[confort] L38-42 contre L3180-3239**, le cadre dit « leçon 1 », « leçon 3 », mais les renvois de fin disent « leçon 1.2 », « leçon 1.7 ». Dans le fichier lu seul, les titres ne portent aucun numéro, et le texte renvoie souvent par le titre. La plateforme numérote 1.x, le dépôt non.
- **[confort] L140-263**, leçon 1. Elle est claire, mais après l'exemple 3 il reste Dijkstra, « Quand tester » et l'affaire Horizon (L261-263) avant les exercices, sans rien à faire. Horizon m'a intéressée, sans rien m'apprendre à refaire (L263 dit elle-même qu'on ne sait pas si des tests auraient suffi). On peut raccourcir.

### Profondeur
Aucune leçon ne m'a paru trop mince. Je sais pourquoi on fait chaque geste, et chaque notion a plusieurs exemples où on casse le code. Le seul excès est la répétition notée plus haut.

### Mots non expliqués
Aucun ne m'a arrêtée. Restent « machine learning » et « régression logistique » (L204, L3274), présentés comme « plus tard », et « basename » (L2629), seulement traduit à demi par « nom unique ». `assert`, `yield`, décorateurs, `with` et context manager, regex et `re.search`, `[:]`, jokers, `echo $?` et `__init__.py` viennent bien des modules 0.1 et 0.2. L'installation de pytest dans le `.venv` vient bien du module 0.0.

### Contradictions entre leçons
Aucune sur le fond. La seule incohérence est la numérotation des renvois.

### Mini-exercices (tous conformes, aucun à l'aveugle)

| Exercice | Ce que j'ai fait | Résultat |
| --- | --- | --- |
| pourquoi-tester-1 | 77, 110, 50, ajout au script | conforme, seul 7 000 est faux (78) |
| pourquoi-tester-2 | script bagages réécrit | conforme, 20 kg donne 500 au lieu de 0 |
| premier-test-1 | dossier reconstitué et lancé | conforme, `collected 2 items` |
| premier-test-2 | test écrit et lancé | conforme, `9890 == 10110`, puis `3 passed` |
| lancer-pytest-1 | trois commandes lancées | conforme : 1, 3, 3 tests |
| lancer-pytest-2 | suite complète | conforme : `1 failed, 6 passed`, code 1, puis `1 passed` et `7 passed` |
| bons-tests-1 | tableau revérifié à la main | conforme, 8 cas |
| bons-tests-2 | code de la solution lancé | conforme, `1 failed, 3 passed`, puis vert |
| pytest-raises-1 | les quatre blocs lancés | conforme : A rouge, B rouge, C vert, D rouge (`TypeError`) |
| pytest-raises-2 | code de la solution lancé | conforme, `2 passed`. Faisable, car `re.escape` est vu dans l'encadré juste avant |
| fixtures-parametrize-1 | raisonnement seul, non lancé | 4 fois, 2 fois, longueur 2 |
| fixtures-parametrize-2 | échec puis correction | conforme, `77 == 407`, puis `2 passed` |
| conftest-1 | raisonnement seul, non lancé | 3 transferts ; fixture introuvable ; 347 au lieu de 5 550 |
| conftest-2 | code de la solution lancé | conforme, `7 passed` |
| parametrize-1 | ligne ajoutée | conforme, 9 tests, `21000-231`, `1 passed` |
| parametrize-2 | code de la solution lancé | conforme, `1 failed, 7 passed`, puis `8 passed` |

Indices utilisés : sans objet, les exercices du module sont hors de cette relecture.

**Ce que je sais faire maintenant :** écrire et lancer des tests pytest, choisir les cas limites à partir d'une règle, tester un refus avec `pytest.raises` et `match`, préparer les données avec des fixtures (dans `conftest.py` si plusieurs fichiers s'en servent) et couvrir plusieurs montants avec `parametrize`.

Mes dossiers d'essai sont dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch1/awa/`, et les sorties complètes dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch1/tools/out.txt`.
