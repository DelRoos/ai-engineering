# Exercice 0.2-ex31 — Vérifier ses messages de commit et ses noms de branche

Rédigé le 26 décembre 2026 (Claude Code, sous-agent rédacteur d'exercice). Dossier :
`00-fondations/02-outils/exercices/31-messages-et-workflow/`. Objectif O5, difficulté 2.
Leçons entraînées : `messages-commit` et `workflows-branches`.

## Fonctions

Trois fonctions pures, sans Git (la règle 3 des consignes communes ne s'applique pas).

1. `check_commit_message(message) -> list[str]` : codes, dans cet ordre,
   `titre-trop-long`, `ligne-vide-manquante`, `ligne-corps-trop-longue` ; `["message-vide"]` seul
   si le message est vide. Lignes vides du début et de la fin ignorées, comme Git.
2. `parse_conventional(title) -> dict` : `{"type", "scope" (ou None), "description"}`, sinon
   `ValueError` en français.
3. `check_branch_name(name) -> list[str]` : codes `espace`, `majuscule` ; `["nom-vide"]` seul si
   le nom est vide ou fait d'espaces.

## Règles retenues, avec leur ligne de leçon

Leçon `messages-commit/lecon.mdx` :

| Règle de l'exercice | Ligne |
| --- | --- |
| Titre de 50 caractères au plus (`titre-trop-long` au-delà) | 15 (« une seule ligne courte, de 50 caractères au plus »), 338 |
| Ligne vide après le titre s'il y a un corps (`ligne-vide-manquante`) | 15, 21 (« la ligne vide […] est importante, sauf s'il n'y a pas de corps »), exemple 3 l. 204-225 |
| Titre seul permis | 21 (« Un petit changement évident peut se contenter d'un titre ») |
| Lignes du corps : 72 caractères (`ligne-corps-trop-longue` au-delà) | 21 (« aller à la ligne vers 72 caractères dans le corps ») |
| Lignes vides du début et de la fin ignorées | 72 (« Git les retire, ainsi que les lignes vides au début et à la fin ») |
| Message vide (`message-vide`) | 249-251, 339 (« un message vide annule le commit ») |
| Forme `type: description` et `type(étendue): description` | 164 |
| Étendue facultative entre parenthèses | 164 |
| Types cités : `feat`, `fix`, `docs`, `test` (d'autres permis) | 164 |
| Casse du type libre : le type est gardé tel quel, `Docs` accepté | 174 (« la casse est libre ») |

Leçon `workflows-branches/lecon.mdx` :

| Règle de l'exercice | Ligne |
| --- | --- |
| Pas d'espace (`espace`) | 73 (« sans espace : Git refuse les espaces ») |
| Minuscules (`majuscule`) | 73 (« Nous te conseillons des minuscules »), 264 |
| Nom non vide (`nom-vide`) | 23 et 73 (nom court et descriptif) : un nom vide ne décrit rien |

Règles **non exigées**, car absentes des leçons : point final du titre, impératif (non vérifiable
par un script), type en minuscules obligatoire, liste fermée de types, `!` de rupture, tirets
obligatoires entre les mots (conseillés, mais un nom d'un seul mot comme `galerie` est correct),
nom réservé `main`.

## Ce que chaque test attrape

`check_commit_message` :
- `test_message_correct_avec_corps`, `test_message_correct_titre_seul` : liste non vide par défaut,
  ligne vide exigée même sans corps.
- `test_titre_de_50_caracteres_accepte` / `..._51_..._refuse` : limite décalée (`>=` au lieu de `>`,
  51 au lieu de 50) ; le titre a 4 lettres accentuées, donc un comptage en octets (`encode()`) échoue.
- `test_titre_long_ne_compte_pas_comme_ligne_de_corps` : limite 72 appliquée aussi au titre.
- `test_ligne_vide_manquante` : ligne vide non vérifiée.
- `test_deuxieme_ligne_faite_d_espaces_compte_comme_vide` : comparaison stricte `== ""`.
- `test_ligne_de_corps_de_72_..._acceptee` / `..._73_..._refusee` : limite décalée du corps.
- `test_ligne_trop_longue_loin_dans_le_corps_et_code_unique` : seule la 2ᵉ ligne vérifiée,
  code ajouté plusieurs fois (`break` oublié).
- `test_trois_problemes_dans_l_ordre` : ordre des codes.
- `test_lignes_vides_au_debut_et_a_la_fin_ignorees`, `test_titre_apres_lignes_vides_trop_long` :
  lignes vides du début non retirées (le titre serait vide).
- `test_ligne_d_espaces_a_la_fin_ignoree` : lignes vides de fin non retirées (80 espaces mesurés).
- `test_message_vide` (3 cas) : message vide non traité, ou mêlé à d'autres codes.

`parse_conventional` :
- sans étendue (`scope` doit être `None`), avec étendue, type `Docs` gardé (mutant `lower()`),
  description qui contient `": "` (seul le premier sépare), description sans espaces au bord.
- 12 titres refusés : pas de `": "`, type absent (`": …"`, `"(galerie): …"`), étendue vide,
  pas d'espace après `:`, description vide ou faite d'espaces, espace dans le type ou l'étendue,
  texte après `)`, parenthèse dans l'étendue. Message d'échec en français si rien n'est levé ; la
  `ValueError` doit avoir un message non vide.

`check_branch_name` :
- noms corrects avec chiffres, points, accent minuscule (`ajout-équipe`) ;
- espace au milieu ou à la fin ; majuscule ASCII et accentuée (`É`, attrape un test `A`-`Z`
  seul) ; ordre `["espace", "majuscule"]` ; nom vide et nom d'espaces (attrape `name == ""` seul).

Mutants essayés à la main (script hors dépôt) : 24 mutants, tous tués (limites ±1, octets,
ligne vide retirée ou stricte, corps qui inclut le titre ou s'arrête à la 2ᵉ ligne, `break` oublié,
lignes vides de début ou de fin non retirées, retour vide, contrôles du type ou de l'étendue
retirés, type mis en minuscules, `":"` sans espace, description non nettoyée, étendue toujours
`None`, contrôles espace ou majuscule retirés, majuscules ASCII seules, nom vide strict, retour
vide des branches).

## Choix faits

- Fonctions pures, pas de dépôt temporaire : il n'y a rien à vérifier dans Git.
- Outils Python déjà vus au module 0.1 : `splitlines()`, `strip()`, `split(..., maxsplit=1)`,
  `find()`, `endswith()`, `lower()`, tranches, `pop()`. Pas de `isupper()` ni d'expression
  régulière, pour ne rien exiger que le module 0.1 n'enseigne.
- Les constantes `MAX_TITLE_LENGTH` et `MAX_BODY_LINE_LENGTH` sont données dans le starter.
- Le contrôle des longueurs de référence du test (50 et 72) est un `assert` au niveau du module,
  pas un test : sinon un test passerait sur le starter (alerte `tests-non-discriminants`).

## Doutes

- **72 caractères** : la leçon dit « vers 72 » (conseil du modèle de Tim Pope). L'exercice en fait
  une limite stricte (plus de 72 = problème). À garder ou à retirer selon l'intégrateur.
- **Type en majuscules** : la consigne demandait de refuser un type en majuscules. La leçon
  (l. 174) dit que la casse est libre : l'exercice l'**accepte** et le garde tel quel. Le mutant
  utile devient « type mis en minuscules », attrapé.
- **Espace interdit dans le type et l'étendue** : la leçon ne le dit pas mot pour mot ; elle
  montre des types d'un mot et l'étendue `catalogue`. C'est la règle qui permet de refuser
  « Ajoute la page: galerie » (type absent). Elle est écrite dans l'énoncé.
- **Nom vide** : la leçon ne parle pas d'un nom vide ; le code `nom-vide` découle de « nom court
  et descriptif ».
- `ENONCE.md` montre les signatures des fonctions dans des blocs de code : `check.py` donnera une
  alerte `fuite-solution` (lignes `def …` communes), comme pour le modèle.

## Renforcement par l’intégrateur — 2026-12-26

`check.py --production` : 39/40 mutants détectés ; survivant `solution/exercice.py:84` (`!= -1` → `!= -2`), qui acceptait un titre comme `docs): corrige le lien` (parenthèse fermante sans ouvrante). Ajout de ce titre aux titres refusés.
