# Exercice 0.2-ex39 — Lire une pull request et vérifier un rapport de bug

Rédigé le 26 décembre 2026, d'après `consignes-exercices.md` (chapitres 8 et 9) et
`outils/production/consignes/exercice.md`. Pur Python, sans Git ni réseau.

Dossier : `00-fondations/02-outils/exercices/39-issues-et-pull-requests/`.
Leçons entraînées : `issues` (règles des mots-clés et rubriques du rapport), `revue-pr` (contexte).

## Source des règles

Page citée : GitHub, « Linking a pull request to an issue »,
https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue
(consultée le 26 décembre 2026, faits f38 à f47 de `issues/sources.yaml`). Rubriques du rapport :
« Quickstart for GitHub Issues » (f23, f24) et le tableau de la leçon `issues`, qui ajoute « Versions ».

## Fonctions

- `find_closed_issues(description) -> list[int]` : découpe le texte en mots (`split()`) ; un mot est
  un mot-clé si, sans `:` final (`removesuffix`) et en minuscules, il est dans `CLOSING_KEYWORDS` ;
  le mot suivant doit commencer par `#` et un chiffre ; le numéro s'arrête au premier non-chiffre.
  Renvoie des entiers triés, sans doublon (`set` puis `sorted`).
- `find_missing_sections(report) -> list[str]` : une ligne est un titre si son premier mot est
  exactement `##` ; le titre est le reste recollé par une espace, en minuscules ; une rubrique va
  jusqu'au titre `##` suivant (quel qu'il soit) ; elle est présente si elle a une ligne non vide.
  Renvoie les rubriques absentes ou vides, dans l'ordre de `BUG_REPORT_SECTIONS`, écrites comme dans
  cette liste.
- Les deux listes `CLOSING_KEYWORDS` et `BUG_REPORT_SECTIONS` sont données dans le starter (comme
  les limites d'ex31).

## Tests (55 en tout, 26 fonctions) et faits suivis

| Test | Ce qu'il attrape | Faits |
| --- | --- | --- |
| `test_chacun_des_neuf_mots_cles_ferme` (×9) | un mot-clé oublié ou mal écrit dans la liste | f40, f41, f42 |
| `test_le_numero_est_un_entier` | numéros renvoyés en texte (`"8"`) | f42 (forme `#NUMÉRO`) |
| `test_majuscules_acceptees` (×3 : `FIXED`, `Resolves`, `CLOSE`) | comparaison sans `lower()` | f45 |
| `test_deux_points_acceptes` (×3) | `:` final non retiré | f45 |
| `test_syntaxe_complete_pour_chaque_issue` | numéro coupé avant la virgule mal lu ; second mot-clé ignoré | f44 |
| `test_numero_sans_mot_cle_devant_ne_ferme_pas` (`Closes: #22, #23`) | tous les `#` d'une ligne pris après un mot-clé | f44, f35 |
| `test_autre_mot_ne_ferme_rien` (×5 : `Corrige`, `Ferme`, `Résout`, `Fixing`, `Closing`) | mot français ou forme hors liste acceptée ; `startswith` | f41 (liste de neuf), f37 |
| `test_renvoi_seul_ne_ferme_rien` | `#44` seul pris pour une fermeture | f35, f37 |
| `test_mot_cle_colle_a_la_fin_d_un_autre_mot` (×4 : `hotfix`, `bugfixes`, `unresolved`, `Reclosed`) | `endswith` ou `in` sur le mot | f41, f42 (consigne de l'intégrateur) |
| `test_issue_d_un_autre_depot_ignoree` | forme `compte/depot#3` prise pour une issue du dépôt | f43 |
| `test_numero_repete_une_seule_fois` | doublon renvoyé | règle de l'énoncé |
| `test_numeros_tries_comme_des_nombres` (105, 9, 40) | pas de tri, ou tri de textes | règle de l'énoncé |
| `test_description_complete_de_pull_request` | texte sur plusieurs lignes, renvoi et mot français mêlés, mots-clés sur la dernière ligne | f35, f40, f44 ; forme de l'exemple 2 de la leçon |
| `test_pas_de_numero_apres_le_mot_cle` (×6 : vide, blancs, mot-clé final, `Fixes #`, `Closes #abc`) | `IndexError` sur le dernier mot ; `int("")` | f42 (il faut un numéro) ; robustesse de l'énoncé |
| `test_rapport_complet` | contenu en liste ou en bloc `~~~` non compté | f23, f24, tableau de la leçon |
| `test_rapport_vide`, `test_texte_sans_titre` | titres renvoyés en minuscules ; liste vide renvoyée | f23 + tableau |
| `test_manquantes_dans_l_ordre_de_la_lecon` | ordre du rapport au lieu de l'ordre de la liste | règle de l'énoncé |
| `test_rubrique_vide_suivie_d_un_titre` | rubrique vide comptée présente | règle de l'énoncé (vide = manquante) |
| `test_rubrique_faite_de_lignes_blanches` | `line != ""` au lieu de `strip()` | règle de l'énoncé |
| `test_derniere_rubrique_vide` | dernière rubrique, jusqu'à la fin du texte | règle de l'énoncé |
| `test_rubrique_inconnue_termine_la_precedente` (`## Contexte`) | seuls les quatre titres connus coupent les rubriques | règle de l'énoncé |
| `test_titre_d_un_autre_niveau_ne_compte_pas` (×3 : `#`, `###`, `##Versions`) | `startswith("##")` | règle de l'énoncé (titres `##` de la leçon) |
| `test_majuscules_ignorees` | titre comparé sans `lower()` | règle de l'énoncé |
| `test_espaces_en_trop_ignores` (début, fin, entre les mots, tabulation) | `strip()` seul, ou découpe fixe `line[3:]` | règle de l'énoncé |
| `test_titre_exact_demande` (×4 : pluriel, titre coupé, mot ajouté) | `startswith` ou `in` sur le titre | titres exacts de la leçon |

Valeurs des tests différentes de celles de l'énoncé (numéros 3 à 105, autres rapports).
Les exemples de l'énoncé reprennent le mini-exercice 1 de la leçon (12, 13, 14-15, 16, 18).

### Cas volontairement non testés (la doc ne les tranche pas)

- Un mot-clé au milieu d'une phrase ou d'un paragraphe : dans les tests, les mots-clés qui ferment
  sont toujours seuls ou sur la dernière ligne. L'énoncé le dit.
- La branche visée par la PR (f39) : la fonction ne reçoit que le texte ; l'énoncé le dit.
- Casse mélangée (`rEsOlVe`) : la doc parle de majuscules (`CLOSES`) ; seuls `FIXED`, `CLOSE` et
  `Resolves` sont testés.
- `Fixes#12` sans espace, `Closes : #10` avec espace avant `:`, `Closes\n#10`, `#012`, `#12abc`.

## Contrôles lancés

- `CHECK_TARGET=solution pytest tests -q -p no:cacheprovider --durations=5` : **55 passed in 0.11 s**
  (0,27 s au second passage) ; aucun test au-dessus de 0,005 s.
- `python outils/check.py 00-fondations/02-outils/exercices/39-issues-et-pull-requests` (starter) :
  55 échecs en 1,62 s, avec les deux messages `NotImplementedError` « À toi de jouer : … » et la
  phrase « La fonction n'est pas encore écrite : complète le fichier dans starter/. ».
- `ruff check` sur `solution/`, `starter/` et `tests/` : vert. `ruff format` appliqué à
  `tests/test_exercice.py` (le `conftest.py`, copié tel quel du modèle, n'est pas reformaté).
- Contrôles statiques de `check.py` appelés seuls (`assertions_sans_message`, `fuite_solution`,
  `documentation`, `secrets`, `ruff`) : aucun constat. `check.py --production` non lancé.

### Mutants essayés à la main (23)

20 tués : `:` non retiré ; pas de `lower()` ; `endswith`, `in` ou `startswith` sur le mot-clé ;
`range(len - 2)` ; pas de tri ; liste au lieu de `set` ; garde `digits == ""` retirée ; mot-clé
retiré de la liste (`fixed`, `resolve`, `close`) ; `startswith("##")` ; titre non mis en minuscules ;
`line != ""` ; seuls les titres connus coupent ; rubriques renvoyées en minuscules ; condition
inversée ; découpe fixe `line.strip()[3:]`.

3 survivants, notés plutôt que testés :
- `break` → `continue` dans la lecture des chiffres : ne diffère que sur `#12abc3` ou `#1-2`,
  formes que la doc ne décrit pas.
- `word.startswith("#")` → `"#" in word` : ne diffère que si le deuxième caractère d'un mot avec
  un `#` plus loin est un chiffre (`x1#`) ; équivalent en pratique.
- `current is not None` retiré : équivalent (`None` ajouté au `set` ne correspond à aucune rubrique).

## Choix faits

- Spécification par mots (`split()`) plutôt que par expression régulière : tout ce qu'il faut a été
  vu au module 0.1 (`split`, `lower`, `startswith`, `isdigit`, `set`, `sorted`, `join`), sauf
  `removesuffix()`, présenté dans le tableau d'outils de l'énoncé. `removesuffix` vient de ruff
  (règle FURB188 contre `if word.endswith(":"): word = word[:-1]`).
- Forme `compte/depot#12` : non traitée ; l'énoncé dit que la fonction renvoie seulement les issues
  du dépôt de la PR, et un test vérifie qu'elle est ignorée (f43 dit qu'elle vise un autre dépôt).
- Rubrique vide = manquante, dit dans l'énoncé.
- Titres : majuscules et espaces en trop ignorés ; `##Versions` refusé (Markdown demande l'espace) ;
  `#` et `###` sont des lignes ordinaires.
- Difficulté 2 (fiche : 2–3).

## Doutes

- La rubrique « Versions » ne vient pas de la doc de GitHub (f23 en cite trois) : c'est un choix de
  la leçon (tableau sans appel de note). L'exercice suit la leçon, comme demandé.
- Les règles de titres (`##` en premier mot, casse, espaces) sont des règles de l'énoncé, pas des
  faits sourcés. Non traités et non testés : un `## Titre` dans un bloc de code, un titre fermé par
  `##` (`## Versions ##`), quatre espaces d'indentation (bloc de code en Markdown).
- `hotfix #21` et `Fixing #15` ne ferment rien : la doc ne les cite pas un par un ; ils découlent de
  la liste fermée de neuf mots (f41) et de la syntaxe `KEYWORD #ISSUE-NUMBER` (f42). Le cas « collé
  à la fin d'un autre mot » est demandé par l'intégrateur.
- `Fixes #` et `Closes #abc` sont des cas de robustesse de l'énoncé, pas des comportements de GitHub
  décrits par la doc.

## Contrôle de production par l'intégrateur — 2026-12-26

`check.py --production --details` : 0 bloquant, 0 alerte. Solution au vert en 0,6 s, 39 Mo au plus. Mutants détectés : 36/39 (92 %).

Les 3 survivants (l. 43, 50, 82) ne changent pas le code. Ils portent sur des `return None` déjà écrits, que le mutant « return None (réponse vide) » remplace par `return None`. Ils viennent d'un défaut de `outils/check.py` (`visit_Return` : `noeud.value is not None` ne reconnaît pas `ast.Constant(None)`). Ce défaut est signalé au mainteneur et n'est pas corrigé ici.

**Après correction de `outils/check.py`** (même jour, accord du mainteneur) : `visit_Return` ne produit plus de mutant pour un `return None` écrit en toutes lettres. Nouveau passage : 0 bloquant, 0 alerte, solution au vert en 1,5 s, 36/36 mutants détectés (100 %).
