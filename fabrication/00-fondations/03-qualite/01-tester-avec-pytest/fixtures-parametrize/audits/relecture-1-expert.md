# Relecture expert : 0.3 / ch. 1 / `fixtures-parametrize`

**Verdict : 0 bloquant, 3 majeurs, 8 mineurs.** La leçon est juste sur le fond : le mécanisme est expliqué et les sources sont fidèles. Une seule affirmation est fausse (l. 314).

Fichier relu, auquel renvoient tous les numéros de ligne : `fabrication/00-fondations/03-qualite/01-tester-avec-pytest/fixtures-parametrize/lecon.mdx`

## Bloquants

Aucun.

## Majeurs

- **[majeur] lecon.mdx:314 : « `E` signifie *error* : le test n'a même pas pu commencer. Il ne dit donc rien sur ton code. » C'est faux dans deux cas que la leçon rend possibles.**
  - Preuve 1 (exécutée) : un bug dans `history.py` (`t["clients"]` dans `cancel_transfer`) donne `test_history.py F.EE` et `ERROR at setup of test_total_after_cancel … KeyError: 'clients'`. La fixture `transfers_after_cancel` appelle le code testé. Son `E` signale donc bien un bug du code.
  - Preuve 2 (exécutée) : une fixture avec `yield` dont le nettoyage échoue (le test a déjà supprimé le fichier) donne `.E`, `ERROR at teardown` et `1 passed, 1 error`. Le test a tourné.
  - La source (f12) dit seulement qu'une dépendance du test a eu un problème. « Rien sur ton code » est une déduction placée juste après le renvoi.
  - Correction : limiter la phrase à ce cas et donner le geste. Par exemple : « Ici, le test n'a pas pu commencer : l'erreur vient de la préparation, pas de l'`assert`. Lis la ligne `ERROR at setup of…`. Si une fixture appelle ton code, comme `transfers_after_cancel`, un bug de ton code donne aussi un `E`. `ERROR at teardown` désigne le nettoyage, après le `yield`. »

- **[majeur] lecon.mdx:9-18 : la préparation du dossier ne suit pas les règles communes et laisse des cas sans issue (défauts 13 et 22).**
  - Rien ne dit que faire si `.venv` n'est pas activé, ni quel message apparaît.
  - « Choisis un autre nom » ne précise pas « dans `mkdir` **et** dans `cd` ». Si Awa ne change que `mkdir`, `cd` l'emmène dans l'ancien dossier, et ses anciens fichiers s'y mélangent.
  - Il manque aussi de créer les fichiers dans ce dossier, de les enregistrer, puis de lancer les commandes dans ce même terminal. Le mot « enregistre » n'apparaît nulle part comme consigne, alors que les l. 158, 207 et 288 font modifier des fichiers puis relancer. Un fichier non enregistré donne l'ancien résultat.
  - Correction : reprendre les formulations de `pourquoi-tester` (l. 26-28) et de `premier-test` (l. 286), et ajouter « enregistre » aux l. 158, 207 et 288.

- **[majeur] docs/glossaire.md : « fixture » n'y est pas (défaut 17).**
  - Preuve : `grep -i fixture docs/glossaire.md` ne renvoie rien. L'entrée n'existe que dans le `journal.md`.
  - Correction : l'intégrer avant l'assemblage. La définition proposée est correcte et identique à celle de `<Vocabulaire>`.

## Mineurs

- **[mineur] lecon.mdx:154 : « pytest prépare seulement ce que le test demande par son nom » est plus fort que la source.** La page citée décrit les fixtures `autouse`, « fixtures you don't have to request » (`b8c5fc8b830fa15b.txt`, l. 406-439). Correction : ajouter « par défaut ».

- **[mineur] lecon.mdx:419 : « le code placé après nettoie, même quand le test échoue » est vrai, mais une limite manque.** Si la fixture plante **avant** son `yield`, son nettoyage ne s'exécute pas. La page citée le dit pour un setup qui lève une exception : « none of the teardown code will run » (l. 851-852). Correction : une phrase après la l. 239 ou dans l'exemple 3.

- **[mineur] lecon.mdx:294 : « `unlink` le supprime sans passer par la corbeille » n'a pas de fait source.** La table du journal ne couvre que `write_text`. `unlink` n'est pas expliqué dans le module 0.1 : il n'y apparaît qu'une fois, dans un exemple (`17-modules-et-paquets.mdx:1310`). Correction : ajouter un fait tiré de la doc `pathlib` déjà lue, et dire près de la l. 272 que `path.unlink()` supprime le fichier, comme `rm`.

- **[mineur] lecon.mdx:306-314 : `E` a deux sens (défaut 16).** C'est le symbole de progression (`.E..`) et aussi la marge des lignes d'erreur. L'extrait ne montre que le second, alors que le symptôme parle du premier. Un test `F` a lui aussi des lignes `E` (l. 100). Correction : ajouter à l'extrait la ligne relevée `test_history.py .E..                                                     [100%]`, et distinguer les deux.

- **[mineur] assets/fixtures-parametrize-schema.svg : écart avec la règle « textes foncés sur des cases claires opaques ».** Les cases ont `fill-opacity` à 0.12 ou 0.14 et le texte est en `#64748b`.
  - Contraste calculé pour ce texte : 4,0 à 4,2 sur fond blanc (sous 4,5), 3,2 à 3,3 sur fond sombre `#0f172a`. Le titre de la case verte tombe à 2,8 sur fond sombre.
  - Correction : fonds opaques clairs (`#e8f0fe`, `#fbeee0`, `#deefed`) et texte `#334155`.

- **[mineur] même schéma : « compte 3 clients » ne correspond pas au texte (défaut 14).** La leçon dit « compte bien trois transferts » (l. 197), et `total_fees` additionne des frais. Correction : « 3 transferts ». On peut aussi rappeler les vrais noms des tests dans le texte. Le reste du schéma est juste et lisible.

- **[mineur] lecon.mdx:423-430 : « décorateur » est redéfini dans `<Vocabulaire>`.** Le terme vient du module 0.1 et la leçon ne l'introduit pas ; `docs/format-contenu.md:131` réserve ce tableau aux termes introduits. Correction : garder seulement « fixture ».

- **[mineur] journal.md, « Doutes : aucun ».** Le journal dit aussi que rien n'a été relevé sous Ubuntu. À reporter dans les doutes. Je n'attends pas de différence dans les extraits montrés, mais je ne l'ai pas vérifié.

## Écarts aux « Ajouts en cours de chapitre »

- Créer dans le dossier, enregistrer, lancer dans le terminal activé : absent (majeur 2). `code .` est présent.
- Changer le nom dans `mkdir` et dans `cd` : absent (majeur 2).
- Messages si `.venv` n'est pas activé (règle 7) : absents (majeur 2).
- Schéma à cases opaques et textes foncés : non respecté (mineur 5).
- Respectés : pas de `receipt.py` et aucun chemin réel. Salif n'est ici qu'un client à 1 000 FCFA, ce qui ne contredit pas la plainte des 21 000.

## Ce que j'ai vérifié

**Gestes rejoués** dans un dossier neuf, blocs extraits de la leçon, Python 3.14.8 et pytest 9.0.3 (sous macOS) :

| Geste | Résultat | Conforme |
| --- | --- | --- |
| Exemple 1, tous les tests | `.F`, `270 == 347`, `test_history.py:17` | oui |
| Exemple 1, test seul | `1 passed` | oui |
| Exemple 2 | `2 passed` | oui |
| Fixture en chaîne | `4 passed` | oui |
| Exemple 3, vert puis rouge | fichier absent dans les deux cas | oui |
| `fixture 'transfer' not found` | texte identique, coupe annoncée | oui |
| Paramètre oublié | `TypeError` identique | oui |
| `transfers()` appelée | `Fixture "transfers" called directly` | oui |
| Mini-exercice 1 | 4 et 2 exécutions, `len` = 2, même objet | oui |
| Mini-exercice 2 | `77 == 407`, puis `2 passed` | oui |
| Dossier final complet | `7 passed` | oui |

Seules les durées diffèrent. L'ordre annoncé (`transfers`, `transfers_after_cancel`, test) est confirmé par `--setup-show`.

- **Tableau des faits** : les 9 phrases sourcées disent la même chose que leurs citations. Les lignes 3, 4, 5 et 8 ont une proximité faible, mais elles reposent sur f3-f4, f5-f6, f7 et f10-f11, qui les prouvent. Seule la phrase qui suit la ligne 9 dépasse sa source (majeur 1).
- **Contrôles** : `sources.py` donne 0 bloquant et 9 alertes, toutes sur des calculs du fil rouge ou des relevés datés, sans suite à donner. `contenu.py --executer` ne signale que le front matter et les sections de chapitre absents, ce qui est normal avant assemblage, plus une alerte : 2 `<Erreur>` au lieu de 3.
- **Longueur** : environ 1 800 mots selon mon comptage approché, tableau compris. Il reste de la marge pour les ajouts.
- **Prérequis** : `[:]` en affectation, `yield`, `write_text` et les décorateurs sont bien vus en 0.1.
- **Périmètre** : `conftest.py` et l'outil de fichiers temporaires sont seulement annoncés ; `scope` et `parametrize` ne sont pas traités. Conforme.
- **Mini-exercices** : une seule réponse défendable chacun, et le second fait modifier du code.
- **Licences et sécurité** : je n'ai repéré ni texte recopié, ni secret, ni donnée réelle.

## Non vérifié

- Le comportement sous Ubuntu/WSL : `code .`, message de `mkdir`, présence de `__pycache__` (désactivé ici par `PYTHONDONTWRITEBYTECODE=1`).
- Le rendu du schéma dans la plateforme : je l'ai vu seulement converti en PNG, sur fond blanc et sur fond sombre.
- La prononciation « fix-tcheur ».
- Aucune recherche web : la version (9.0.3) est fixée par la formation, et la leçon ne cite ni prix, ni loi, ni offre.

La leçon n'a pas été modifiée.
