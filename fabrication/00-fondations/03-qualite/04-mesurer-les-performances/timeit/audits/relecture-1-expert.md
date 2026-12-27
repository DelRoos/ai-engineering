# Relecture expert de la leçon 4.4 `timeit` (27 décembre 2026)

Fichier : `fabrication/00-fondations/03-qualite/04-mesurer-les-performances/timeit/lecon.mdx`

**Verdict : aucun bloquant, 4 importants, 7 mineurs.** Les commandes, les sorties et les citations tiennent. Les défauts portent surtout sur ce que voit une apprenante en Python 3.12 et sur des conclusions qui dépassent la sortie. Les remplacements ajoutent environ 60 mots nets (estimation) : la leçon reste sous 1 850.

## Bloquant

Aucun.

## Important

**1. Ligne 77 : le cas d'Ubuntu 24.04 (3.12) est à moitié dit (défaut 4, doute caché).**
- Texte : « Avec Python 3.12, nous avons vu les deux presque à égalité dans le premier ordre. Dans les deux versions de Python, l'ordre des appels change le résultat. »
- Problème : le journal dit « L'ordre ne change le gagnant qu'avec 3.14 », la leçon ne le dit pas. L'apprenante verra en général `format_comma` gagner dans les deux ordres, alors que l'introduction et « Le gagnant a changé » annoncent l'inverse.
- Preuve, en 3.12 :

| Ordre | Mes essais (`format_comma` / `format_loop`) | Relevé 3.12 n° 03 |
| --- | --- | --- |
| `format_comma` d'abord | 52,8/57,9 ; 51,2/54,6 ; 64,3/58,3 ; 51,4/57,2 | 15,3/16,9 ; 14,5/15,4 ; 14,2/14,8 |
| `format_loop` d'abord | 30,1/47,5 ; 40,1/61,6 ; 39,2/57,8 ; 41,6/67,0 | 11,4/15,7 ; 12,8/19,9 ; une aberrante, 55,5/16,5 |

- Dans l'ordre inversé, hors mesure aberrante, `format_loop` prend de 38 à 61 % de temps en plus.
- Remplacer ces deux phrases par :

> Avec Python 3.12, celui d'Ubuntu 24.04, tu verras peut-être `format_comma` gagner dans les deux ordres. Mais son avance dépend de l'ordre. Chez nous, elle était presque nulle dans le premier, et de plus d'un tiers dans l'autre. Dans les deux versions de Python, l'ordre des appels change donc le résultat.

Garder ensuite « Cette mesure ne départage donc personne. », en retirant « donc » pour éviter la répétition.

**2. Lignes 262-266 : la correction peut effacer le travail de l'apprenante (défaut 6).**
- Texte : « renomme-le. » puis `mv timeit.py compare_labels.py`.
- Preuve : elle vient de créer `compare_labels.py` dans ce même dossier (exemple 2). Essai avec les deux fichiers présents : `mv` rend le code 0, sans message, et l'ancien `compare_labels.py` est perdu.
- Remplacement :

> **Correction :** renomme-le, avec un nom qui n'existe pas encore dans le dossier. Sinon, `mv` remplace l'autre fichier sans prévenir.
>
> ```bash
> mv timeit.py my_timing.py
> ```

**3. Lignes 319 et 321 : deux conclusions contredites par le tableau (défauts 15 et 30).**
- « L'ensemble, lui, a peu changé. » Le tableau passe de 26 à 53,1 nanosecondes, soit le double.
- « Moussa a mesuré juste ». Il conclut « C'est pareil », alors que le tableau donne 86,3 contre 26, soit 3,3 fois.
- Remplacement ligne 319, dernière phrase :

> L'ensemble, lui, n'a fait que doubler, pour 1 000 fois plus de clients.

- Remplacement ligne 321, première phrase :

> Avec 4 clients, Moussa pouvait dire « l'écart ne compte pas ». Mais ses données étaient trop petites pour conclure.

**4. Lignes 170-174 : `number` et le code passé en texte ne sont pas assez expliqués (défauts 12 et 34).**
- « c'est à toi de le donner, avec `number` » ne dit pas comment le choisir. La leçon explique ligne 101 que timeit vise 0,2 seconde par série. Or les séries du script durent 0,055 à 0,137 seconde, sans un mot.
- Rien ne dit que `repeat` reçoit le code sous forme de texte. C'est pourtant ce qui explique `f"{name}(125_000)"` et le besoin de `globals()`.
- La leçon 4.5 (`optimiser-boucles/lecon.mdx`, ligne 344) passe une fonction à `timeit.repeat`, avec `repeat=5`. Rien ne le prépare ici.
- Remplacement de la puce « Le nombre de tours » :

> - **Le nombre de tours** : c'est à toi de le donner, avec `number`. Sans lui, chaque série fait un million de tours[^python-timeit]. Ici, 100 000 tours gardent le script rapide. Si les durées de la liste varient beaucoup, augmente ce nombre.

- Remplacement du début de la puce « Les noms » :

> - **Les noms** : le code à mesurer est un texte, comme `"format_loop(125_000)"`. timeit ne voit pas les noms de ton fichier. `globals()` est une fonction de Python qui les renvoie tous, dans un dictionnaire.

La fin de la puce (« Sans ce paramètre… ») ne change pas. Pour la 4.5, expliquer sur place qu'on peut aussi donner une fonction.

## Mineur

**5. Ligne 121 : répétition de la leçon 4.1.**
- Le fond est cohérent. Mais la 4.1 (« Une seule mesure ne suffit pas ») dit déjà : « Pourquoi pas la moyenne ? Les gêneurs ajoutent du temps… La plus petite est donc la moins gênée », avec la même source.
- Remplacement du paragraphe :

> C'est la règle de la leçon 4.1 : garde la plus petite durée, pas la moyenne. Un navigateur ouvert peut ralentir ton code, il ne peut pas l'accélérer. Les séries longues viennent en général de ces autres programmes, pas de Python[^python-timeit]. timeit applique cette règle pour toi.

**6. Ligne 184 : « le même conseil » va plus loin que la source (défaut 10).**
- La FAQ dit seulement « You should always find the hot spots in your program before attempting to optimize any code ». Elle ne parle pas de multiplier le gain par le nombre d'appels.
- Remplacement :

> La documentation de Python conseille de chercher d'abord l'endroit qui prend du temps[^python-faq].

**7. Ligne 125 : cause incomplète.**
- Texte : « d'autres programmes ont occupé notre PC pendant toute la mesure. »
- Le journal dit que le PC a été « très chargé, puis bridé par la chaleur » (vitesse limitée à 23 à 41 %). Le relevé 04 n'indique ni l'heure ni la part de la chaleur.
- Remplacement :

> Le même jour, notre PC est resté très chargé, et peut-être ralenti par la chaleur, pendant toute la mesure.

**8. Ligne 321 : « Tu verras au chapitre 7 » est ambigu.**
- Les ensembles sont aussi au chapitre 7 du module 0.1, et la leçon cite « module 0.1, chapitre 6 » plus haut.
- Remplacement :

> Tu verras au chapitre 7 de ce module pourquoi l'ensemble résiste si bien.

**9. Ligne 254 : sortie sans date.**
- Remplacement :

> ton script s'appelle `timeit.py` et s'arrête sur ce message, relevé le 27 décembre 2026 avec Python 3.12 :

**10. Ligne 182 : « **millisecondes** » en gras, absent du glossaire et des propositions du journal (défaut 17).**
- Le terme est déjà défini dans le tableau de la ligne 109. Retirer le gras.
- `timeit`, « microseconde » et « préparation » manquent aussi dans `docs/glossaire.md`. Les trois entrées proposées au journal conviennent : à reporter à l'assemblage.

**11. Schéma : la 4e barre n'a aucune partie rayée (défaut 14).**
- Le texte dit « la moins dérangée », et la ligne 125 dit que les cinq séries peuvent être fausses. Le dessin suggère une série parfaite.
- Correction facultative : ajouter après `la quatrième barre` un petit bout rayé, plus court que les autres (par exemple `x="194" width="8"`), et décaler « la plus courte ». Le texte alternatif deviendrait :

> La quatrième barre a la plus petite partie rayée : c'est la plus courte.

## Confirmé

**Sources**
- Les citations employées sont exactes : timeit 3.14 (f1 à f13), FAQ (f15), pyperf (f16).
- Licences : PSF v2 en bas de la page timeit, MIT pour pyperf sur sa page GitHub. Je n'ai vu aucune copie dans le texte.
- « L'outil pyperf affiche plutôt la moyenne et l'écart » est fidèle. La page reproche à timeit d'afficher le minimum.

**Lecture de la sortie**
- « best of 5 », le nombre de tours et la durée de la meilleure série divisée par ce nombre correspondent à la doc.
- Les nombres de tours affichés sont cohérents avec le seuil de 0,2 seconde, y compris dans le mini-exercice 1.
- La préparation tourne avant chaque série : vérifié avec `-n 2 -r 3` et deux `print`, en 3.14 et 3.12.

**Code rejoué en 3.14 et 3.12, PC très chargé (charge de 45 à 90)**

| Point | 3.14 | 3.12 |
| --- | --- | --- |
| `format_loop` / `format_comma` par timeit | 2,0 à 2,4 | 2,3 à 2,9 |
| `sorted()` / `.sort()` sur la liste déjà triée | 17 | 19 |
| Sans `-s`, l'import est compté (`format_comma`) | 6,7 contre 5,1 usec | 14,1 contre 3,8 usec |

- `.copy().sort()` revient au niveau de `sorted()` dans les deux versions.
- `format_split` est la plus rapide des trois, et donne bien `20 0 FCFA` et `125 125 FCFA`.
- `NameError` sans `globals`, `IndexError: pop from empty list`, `-u usec` et l'avertissement `likely unreliable` : conformes.
- `AttributeError` avec un fichier `timeit.py` : texte exact en 3.12, conseil de renommer en 3.14. `python -m timeit` échoue aussi dans ce dossier.

**« La première appelée semble payer une mise en route »**
- La prudence est justifiée. En 3.14, avec une fonction vide appelée d'abord, `format_comma` gagne aussi dans le premier ordre (3 essais sur 3). En 3.12, l'effet est peu net.

**Calculs et conclusions**
- Justes : 2,3 fois, 7 ms, près de 10 %, 18 fois, plus de 1 000 fois, 5 fois, 0,2 seconde, 656 microsecondes.
- « Ce gain ne compte pas » reste vrai sur un PC plusieurs fois plus lent.

**Forme**
- Guillemets sans risque dans Bash : ni `$`, ni `!`, ni apostrophe inverse dans les commandes.
- Aucune phrase de plus de 20 mots, aucun code en ligne de plus de 35 caractères (le plus long en fait 31).
- Périmètre respecté : pas de notation O, pas de cours sur `cProfile`, chapitres 6 et 7 seulement annoncés.
- `enumerate`, `:,`, `.copy()`, `__name__` et `.sort()` / `sorted()` sont déjà dans le module 0.1.
- Schéma regardé en image : lisible, numéros d'étapes accordés au texte.

`contenu.py`, lancé sur la leçon seule, ne signale que l'absence du front matter et des sections de chapitre, plus une alerte sur le nombre de blocs `<Erreur>`. C'est normal avant assemblage.

## Non vérifié

- Rien n'a tourné sous Ubuntu, WSL ou un Core i3 : essais sur macOS seulement.
- Les durées absolues de la leçon : le PC était trop chargé, j'ai jugé les rapports. Celles que j'ai recherchées dans les relevés y sont bien.
- Le tableau du mini-exercice 2 vient du relevé « calme ». Mes mesures de `in` sur 4 éléments étaient trop bruitées pour confirmer l'écart de 3,3 fois.
- Le rendu dans la plateforme (`visuel.py`) et la compilation MDX n'ont pas été lancés.
- Votre compte de 1 746 mots : je n'ai pas reproduit la mesure exacte du contrôle.

Aucun fichier du dépôt n'a été modifié par mes soins. Mes essais sont dans `/private/tmp/claude-501/s/905996829603/scratchpad/expert-4-4/`.
