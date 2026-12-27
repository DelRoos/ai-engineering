# Relecture expert : `0.3/bons-tests` (27 décembre 2026)

Fichier relu : `fabrication/00-fondations/03-qualite/01-tester-avec-pytest/bons-tests/lecon.mdx`. Je ne l'ai pas modifié.

**Verdict : 0 bloquant, 4 majeurs, 11 mineurs.** Le code, les sorties et les calculs sont justes. Les défauts portent sur la continuité avec la leçon 3, la préparation du dossier, le mot « bord » et le glossaire.

## Bloquants

Aucun.

## Majeurs

- **[majeur] lecon.mdx:3 : l'histoire contredit la leçon 3.**
  - Preuve : `lancer-pytest/lecon.mdx` (l. 22-30) donne déjà le `fees.py` de Mireille avec son contrôle des montants, et il est correct (`amount < MIN_AMOUNT`). Il a six tests, dans deux fichiers. Ici, Mireille « a aussi ajouté un contrôle », il est faux (`<=`), et elle n'a que « deux tests ». Awa vient de lire la bonne version. C'est le défaut n° 27 de `redaction.md`.
  - Correction : une phrase de raccord. Par exemple : « Reviens au jour où Mireille a ajouté le contrôle des montants. Sa première version contenait une erreur, et elle n'avait que deux tests. » Autre choix : une retouche récente du `if`.

- **[majeur] lecon.mdx:63-69 : préparation du dossier incomplète (écart avec « Ajouts en cours de chapitre »).**
  - Preuve : il manque `code .`. La leçon ne dit pas de créer les fichiers dans ce dossier, de les enregistrer, puis de lancer les commandes dans le terminal Ubuntu où `.venv` est activé. Les leçons 2 et 5 ont `code .`.
  - « Choisis un autre nom » ne précise pas « dans `mkdir` **et** dans `cd` ». Si `mkdir` échoue et qu'Awa tape quand même `cd`, elle travaille dans l'ancien dossier.
  - Rien sur le `.venv` non activé (règle 7) : ni `Command 'python' not found`, ni `No module named pytest`, ni « n'installe rien, relance `source` ».
  - Correction : reprendre les formulations de `premier-test/lecon.mdx` l. 50-53 et 284.

- **[majeur] lecon.mdx:29, 31 et 40 : « bord » a deux sens.**
  - Preuve : l. 31, le schéma et la solution 1 (« trois bords : 0 et 1… ») placent le bord **entre** deux valeurs. L. 29 parle d'une « valeur placée sur ce bord », et l. 40 de « celle du bord », avec celle d'avant et celle d'après. Si le bord est entre 499 et 500, aucune valeur n'est dessus, et Awa ne peut pas dire quelles sont les trois valeurs. L'article cité consacre sa section 2 à cette confusion (« Boundary values are not the same as borders », page `4b50ca9287a04890`).
  - Correction l. 29 : « Une valeur située juste à côté de ce bord, la première ou la dernière d'une famille, s'appelle un **edge case** ».
  - Correction l. 40 : « la valeur limite et ses deux voisines, par exemple 499, 500 et 501 ».

- **[majeur] docs/glossaire.md:600 : la définition de « edge case » ne correspond pas à la leçon.**
  - Preuve : le glossaire dit « Situation rare ou extrême qui fait souvent planter un programme ». Dans la leçon, 500 FCFA n'est ni rare ni extrême. De plus, `+ 500` au lieu de `+ 999` donne un résultat faux sans plantage.
  - Correction : appliquer la définition proposée dans le journal. Elle est juste, avec la même catégorie A et la même prononciation. À faire en même temps que la leçon (défaut n° 17).

## Mineurs

- **[mineur] lecon.mdx:40 : « Certaines équipes » n'est pas dans la source, et le « pourquoi » manque.** Le syllabus dit « Certaines variantes de cette technique identifient trois valeurs » (§ 4.2.2). L'article donne un exemple parlant : si `x <= 10` est écrit `x == 10`, 10 et 11 ne voient rien, mais 9 le voit. Correction : écrire « Une variante teste trois valeurs », et ajouter cet exemple en une phrase, reformulé.

- **[mineur] lecon.mdx:193 : un test, un comportement, ou un seul `assert` ?** Le passage laisse croire que plusieurs `assert` sont toujours une faute. La source parle d'un seul comportement, pas d'un seul `assert`. Correction : ajouter « Deux `assert` sur le même résultat restent permis : ils vérifient un seul comportement. »

- **[mineur] lecon.mdx:44 : raison du test séparé absente.** La source l'explique : un refus peut en cacher un autre (« afin de s'assurer que les défaillances ne sont pas masquées », § 4.2.1). Correction : ajouter « sinon, un échec peut en cacher un autre ».

- **[mineur] lecon.mdx:31 : horaire ambigu.** « Ouvert de 8 h à 17 h » ne dit pas si 17 h est inclus. C'est l'ambiguïté dénoncée l. 17. Correction : « dernier client accepté à 17 h ».

- **[mineur] lecon.mdx:212 : `Ctrl+Z` donné pour VS Code seulement.** La l. 71 propose aussi nano, où l'annulation se fait autrement. Correction : ne garder que VS Code, ce qui va avec `code .`, ou dire de retaper la bonne ligne.

- **[mineur] lecon.mdx:216 et 236 : faut-il taper ces cas ?** Les deux encadrés `<Erreur>` donnent un nom de fichier, mais ne disent pas si Awa doit les créer ni modifier `RATE_PER_THOUSAND`. La leçon 5 précise « lis ce cas sans modifier ton `fees.py` ». Correction : ajouter la même précision, ou dire de remettre 11.

- **[mineur] lecon.mdx:201-208 : tableau peu lisible seul.** La colonne « Tests rouges » contient des montants. Correction : la renommer « Montant dont le test devient rouge ».

- **[mineur] lecon.mdx:29 et suite : usage du terme.** « edge case » est en catégorie A, donc employé en anglais ensuite (guide § 3.1). La leçon dit « cas limite » partout après la définition. Ce choix suit le titre de la fiche et les règles communes. À confirmer par l'intégrateur, ou réemployer « edge case » une ou deux fois.

- **[mineur] lecon.mdx:253-279 : règle de retrait réutilisée par la leçon 8.** Le mini-exercice `parametrize-2` a la même règle (1 à 2 000 gratuit, 2 001 à 50 000 à 100 FCFA). Le tableau des cas est donc déjà corrigé ici. C'est acceptable si c'est voulu, mais la leçon 8 devrait alors le dire.

- **[mineur] assets/bons-tests-schema.svg : contraste faible, et écart avec l'ajout « textes foncés sur des cases claires opaques ».**
  - Preuve : les fonds sont semi-transparents (`fill-opacity` 0.10 à 0.12). Contrastes calculés sur fond blanc :

    | Texte | Contraste |
    | --- | --- |
    | Bleu | 3,2:1 |
    | Vert | 3,25:1 |
    | Gris des montants | environ 4,1:1 |
    | Rouge | 4,1:1 |

  - Réduit à 360 px, le texte fait 15 px : le seuil courant est alors 4,5:1.
  - Correction : fonds clairs opaques et textes plus foncés de la même teinte.

- **[mineur] assets/bons-tests-schema.svg et lecon.mdx:33 : « Bord 1, 2, 3 » ne sont jamais nommés dans le texte ni dans le texte alternatif** (défaut n° 14). Correction : écrire « le bord 1 (499 / 500) et le bord 3 (500 000 / 500 001) se lisent dans la règle ; le bord 2 se calcule ».

## Écarts avec « Ajouts en cours de chapitre » (une ligne chacun)

- `code .`, création et enregistrement des fichiers, terminal Ubuntu : **absents** (majeur ci-dessus).
- Changer le nom dans `mkdir` et dans `cd` : **absent** (majeur ci-dessus).
- Schéma avec textes foncés sur cases opaques : **non respecté** (mineur ci-dessus).
- `receipt.py` non réutilisé : respecté.
- Salif pour les 21 000 FCFA : sans objet ici, le client est Brice, pour un autre montant.
- Piège du `.pyc` : relevés rejoués avec `PYTHONDONTWRITEBYTECODE=1`, résultats identiques.

## Ce que j'ai vérifié

**Gestes rejoués** dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch1/expert-bons-tests/` (Python 3.14.8, pytest 9.0.3, `COLUMNS=80`). Les blocs sont extraits de la leçon et comparés sans tenir compte des durées.

| Geste | Résultat |
| --- | --- |
| Exemple 1 | `2 passed`, identique |
| Exemple 2, avec `<=` | `1 failed, 5 passed`, rapport identique ligne à ligne |
| Exemple 2, corrigé | `6 passed`, identique |
| Dégât `>= MAX_AMOUNT` | rouge : 500 000 seul, conforme |
| Dégât `+ 500` | rouge : 4 546 seul, conforme |
| Dégât `return fee` | rouges : 1 000 et 500, conforme |
| Dégât `MIN_AMOUNT = 400` | aucun rouge, conforme |
| Taux 12 | `assert 240 == 220`, conforme |
| Taux 12, `test_copy.py` et `test_no_assert.py` | verts, conforme |
| Mini-exercice 2, `> 10` | `1 failed, 3 passed`, identique |
| Mini-exercice 2, `>= 10` | `4 passed`, conforme |
| Tout le dossier à la fin | `12 passed` |

- **Calculs** : 499 501 montants, 4 545,45, 49,995 et 50,006 sont exacts, comme les huit lignes du tableau.
- **Mini-exercices** : une seule réponse défendable à chacun. Le mini-exercice 1 est juste (trois bords, six valeurs) et accepte d'autres cas normaux. Le second fait écrire du code.
- **Fidélité aux sources** : les 11 lignes du tableau des faits sont fidèles. J'ai ouvert les pages pour les lignes à faible proximité (2, 4, 5, 6, 9 et 10) : les citations y figurent et les nuances « peut » et « sans doute » sont gardées. Les § 4.2.1 et 4.2.2 du syllabus sont les bons.
- **Contrôles** : `verifier_lecon` avec exécution et compilation MDX ne donne aucun bloquant ni alerte, et je compte environ 1 680 mots. Il reste donc de la place pour les ajouts. `sources.py` donne 0 bloquant et 22 alertes, toutes sur la règle fictive ou les relevés. Lancé directement sur la leçon, `contenu.py` signale 17 bloquants de front matter et de sections : c'est normal pour une leçon non assemblée.
- **Périmètre, sécurité et licences** : `pytest.raises` et `parametrize` ne sont pas anticipés. Je n'ai vu aucune commande destructive, donnée réelle, recopie de source ou recommandation d'assistant IA.
- **Termes en gras** : « Symptôme », « Cause » et « Correction » sont des étiquettes, pas des termes. Faux positifs du tableau.

## Non vérifié

- Les gestes sous Ubuntu (WSL) : rejeu fait sous macOS. Aucune ligne montrée ne dépend du système.
- L'affichage dans la plateforme (`visuel.py`) : je n'ai regardé qu'un rendu du SVG, coupé en bas par l'outil d'aperçu. Le bas du schéma est vérifié dans le code du fichier seulement.
- Les pages en ligne du jour : comparaison faite avec les textes gardés dans `fabrication/pages/`, sans nouvelle recherche web. La leçon ne contient ni prix, ni version, ni loi.
