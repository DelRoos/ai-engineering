# Relecture expert : 0.3 / `parametrize`

**Verdict : 0 bloquant, 4 majeurs, 13 mineurs.** Rien de faux dans le code ni dans les sorties. À corriger surtout : un piège annoncé sans explication, et les écarts aux règles communes.

Sauf mention contraire, les lignes renvoient à `fabrication/00-fondations/03-qualite/01-tester-avec-pytest/parametrize/lecon.mdx`.

## Ce qui a été rejoué

Dossier neuf : `/private/tmp/claude-501/s/905996829603/scratchpad/ch1/expert-parametrize/` (Python 3.14.8, `COLUMNS=80`).

- **Gestes de la leçon** : tous rejoués dans l'ordre, sauf la préparation (`source`, `mkdir`, `code .`). Toutes les sorties montrées sont identiques, durées mises à part : boucle verte puis rouge, 2 failed / 4 passed, 6 passed, 8 cas nommés, `-k minimum_fee` (2 passed, 6 deselected), `test_history.py`, et les trois messages d'erreur.
- **Mini-exercice 1** : 9 tests, identifiant `21000-231`, puis 1 passed. Juste.
- **Mini-exercice 2** : 1 failed / 7 passed, puis 8 passed. Juste, avec deux valeurs pour chacun des 3 bords.
- **Guillemets** : sans eux, bash marche et zsh répond `no matches found`. L'identifiant accentué s'affiche bien `montant_\xe9lev\xe9`.
- **Contrôles** : `contenu.py --lecon 0.3 parametrize --executer` donne 0 bloquant, 0 alerte. `sources.py` donne 0 bloquant et 13 alertes ; celles que j'ai lues portent sur les règles fictives et les relevés.
- **Longueur** : environ 1 610 mots, aucune phrase de plus de 20 mots selon mon comptage.
- **Glossaire** : `parametrize` (A) et « identifiant de test » (B) sont présents et conformes. `tableau-faits.md` les donne encore absents, car il est antérieur à l'ajout.

## Bloquants

Aucun.

## Majeurs

- **[majeur] lecon.mdx:144 — le piège de la liste modifiable est annoncé, mais jamais expliqué.**
  - Le défaut : « Pour une liste modifiable, c'est un piège : l'exemple 3 montre quoi faire. » La leçon ne dit pas ce qui se passe. L'exemple 3 montre le remède, pas la panne. Une lectrice attentive peut objecter que chaque ligne a sa propre liste.
  - La preuve : elle aurait raison dans le cas simple. Avec `[([1,2],1), ([1,2],1)]`, les deux cas passent. La panne n'arrive que si le **même objet** sert à plusieurs tests : une constante `S` citée sur deux lignes (le 2e cas échoue), ou deux `parametrize` empilés (idem). La page citée dit que la modification se voit dans les appels suivants (« the mutations will be reflected in subsequent test case calls »).
  - La correction : ajouter une ou deux phrases. Par exemple : « Si deux lignes utilisent la même liste, et qu'un test la modifie, le test suivant la reçoit déjà modifiée. C'est le piège de la liste partagée, vu avec les fixtures. »

- **[majeur] lecon.mdx:22-31 — préparation incomplète (règle 7 et « Ajouts »).** Il manque trois choses, présentes dans la leçon sur les fixtures :
  - changer le nom dans `mkdir` **et** dans `cd` : « choisis un autre nom » ne suffit pas ;
  - créer les fichiers dans le dossier ouvert par `code .`, les enregistrer, puis lancer les commandes dans le terminal Ubuntu où `.venv` est activé ;
  - les messages `Command 'python' not found` et `No module named pytest` : ne rien installer, relancer `source`.
  - La correction : reprendre les phrases de `../fixtures-parametrize/lecon.mdx`.

- **[majeur] lecon.mdx:383 — l'origine de la règle des retraits n'est pas dite.**
  - Le défaut : la règle commune demande de dire qu'elle vient du mini-exercice 1 de `bons-tests`. « inventée elle aussi » la présente comme nouvelle.
  - La preuve : le tableau des 8 cas y est déjà corrigé, avec les mêmes montants.
  - La correction : « Tu connais cette règle : tu as écrit son tableau de cas dans la leçon sur les cas limites. » Préciser aussi « montants entiers », comme là-bas.

- **[majeur] lecon.mdx:251 et 346-362 — l'oubli symétrique d'un nom n'est pas traité.**
  - Le défaut : l'encadré couvre un nom présent dans le décorateur et absent de la fonction. L'inverse est tout aussi courant, et son message égare.
  - La preuve : avec `parametrize("amount", …)` et `def test(amount, expected)`, j'obtiens `ERROR at setup`, puis `fixture 'expected' not found`. La lectrice cherchera une fixture qu'elle n'a jamais voulue.
  - La correction : une phrase après la ligne 251, qui en découle directement : « Si tu oublies un nom dans le décorateur, pytest répond donc `fixture 'expected' not found`. » Relever la sortie.

## Mineurs

**Écarts aux règles communes, section « Ajouts »**

- **[mineur] lecon.mdx:366** — « Un client s'est plaint pour un transfert de 21 000 FCFA ». Ce client s'appelle Salif dans toutes les leçons. → « Salif s'était plaint… ».
- **[mineur] lecon.mdx:191** — « qui saura que 4 546 est un bord ? » Un bord est la frontière entre deux familles ; 4 546 est la valeur juste à côté. → « est un cas limite ». Les lignes 243 et 398 emploient bien « bord ».
- **[mineur] lecon.mdx:327-362** — les encadrés d'erreur ne disent pas s'il faut taper ces cas. → « Lis ces cas sans modifier ton fichier », ou dire quoi remettre.
- **[mineur] assets/parametrize-schema.svg** — la règle demande des textes foncés sur des cases claires opaques. Ici, les cases sont transparentes (`fill="none"` ou opacité 0,12) et les textes de couleur moyenne. Contraste estimé sur fond blanc, par connaissance et non mesuré : environ 3,7 pour le bleu `#3b82f6` et le vert `#0d9488`, sous le seuil de 4,5. → Assombrir les textes et rendre les fonds opaques.
  - Le reste du schéma est juste : contenu exact, texte à 15 px une fois réduit à 360 px, sens porté aussi par des symboles et des mots, texte alternatif fidèle.

**Exactitude et nuances**

- **[mineur] lecon.mdx:16** — « il y a six lignes à corriger ». Il y en a sept : les six appels et la ligne `from fees import compute_fee`. → « sept lignes », ou « six appels à corriger, plus l'import ».
- **[mineur] lecon.mdx:139 et 183** — condition perdue. L'identifiant reprend la valeur pour les nombres, textes, booléens et `None` (fait f8). Pour un autre objet, il vient du nom du paramètre : relevé `[xs0-1]` pour une liste. → Ajouter « pour des nombres et des textes ».
- **[mineur] lecon.mdx:189** — « Si aucun fichier ne correspond, Bash laisse le texte tel quel ». La source pose une condition (option `nullglob` désactivée) et cite aussi `failglob`. → Ajouter « par défaut », comme dans f14.
- **[mineur] lecon.mdx:189** — « un autre shell, comme zsh » : préciser que c'est le shell par défaut des Mac récents, système accepté par la formation (non vérifié dans une page lue : à sourcer). Le message `no matches found` est aussi le seul relevé sans date.
- **[mineur] lecon.mdx:128-130** — « Il reçoit deux arguments » et « dans un seul texte » sont présentés comme la seule forme. La doc accepte aussi une liste ou un tuple de noms, et d'autres arguments facultatifs. → « Ici, il reçoit deux arguments ».
- **[mineur] lecon.mdx:226** — piège voisin non signalé : `[(499,), (500_001,)]` avec un seul nom transmet le tuple entier, d'où une `TypeError` (relevé). Une demi-phrase suffit.

**Clarté**

- **[mineur] lecon.mdx:142** — le schéma arrive sans phrase d'introduction. Il montre 3 montants et « 3 tests », alors que le texte vient de dire six. → « Le schéma montre trois des six montants. »
- **[mineur] lecon.mdx:329-338** — la commande n'est pas donnée. À ce stade, le dossier contient aussi `test_history.py` : `python -m pytest` seul devrait afficher `collected 3 items / 1 error` (déduction, non relevée). La sortie montrée vient de `python -m pytest test_fees.py`. → Indiquer cette commande.
- **[mineur] lecon.mdx:272** — `transfers[:] = […]` n'est pas réexpliqué, alors que chaque leçon doit être autonome. La ligne 315 dit seulement que la liste est modifiée. → « `[:]` remplace le contenu de la liste reçue, comme dans la leçon sur les fixtures. »

## Fidélité aux sources

J'ai comparé les 12 lignes du tableau aux pages en cache.

- **9 lignes conformes** : 2, 5, 7 à 12, et 1 sous réserve du mineur sur les lignes 128-130. Les proximités faibles viennent de la traduction.
- **3 lignes à nuancer** : 3 (identifiants), 4 (piège sans mécanisme) et 6 (condition Bash).
- Les URL pytest visent bien la version 9.0.x. Je n'ai repéré aucune recopie longue, et les licences sont indiquées dans `sources.yaml`.

## Non vérifié

- Le comportement sous Ubuntu/WSL : tout a été rejoué sous macOS.
- L'ouverture par `code .` et l'activation de `~/projets/ai-engineering/.venv`.
- L'affichage du schéma dans la plateforme : je l'ai seulement converti en image, à 360 px sur fond blanc et à 600 px sur fond sombre.
- Les pages en ligne : comparaison avec les copies du dépôt, sans nouvelle consultation du web.
