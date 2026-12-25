# Relecture expert — 0.2/markdown-avance (passe 1)

Relecture effectuée selon `.claude/agents/relecteur-expert.md`.

## Contrôles automatiques et métriques

- `python outils/contenu.py --lecon 0.2 markdown-avance ../ai-engineer-fabrication/00-fondations/02-outils/05-vscode-et-markdown/markdown-avance/lecon.mdx --executer` : **RÉUSSI** (0 bloquant, 0 alerte).
- `python outils/production/sources.py ../ai-engineer-fabrication/00-fondations/02-outils/05-vscode-et-markdown/markdown-avance` : **RÉUSSI** (0 bloquant, 0 alerte).
- Volume de prose : **1 858 mots** hors blocs de code, balises MDX et notes de bas de page (dans la plage attendue de 1 200 à 2 000 mots).
- Conformité étape 0 (`AGENTS.md` § 6) : aucun assistant de code IA mentionné ; aucun secret ni donnée personnelle.
- Licences des sources (`sources.yaml`) : `CC BY 4.0` (GitHub Docs, VS Code Docs) et `CC BY-SA 4.0` (GFM Spec), compatibles avec `CC BY-SA 4.0` / `MIT`.
- Glossaire : `caractère d'échappement` est bien présent dans `docs/glossaire.md` (ligne 134). Les trois termes hors glossaire (`GFM`, `backtick`, `texte alternatif`) sont laissés pour proposition au mainteneur.

---

## Bloquant

- [bloquant] `lecon.mdx:39` — Syntaxe cassée pour l'exemple de double backtick en ligne (` `` `` echo `date` `` `` `) : en CommonMark/GFM, deux backticks suivis d'un espace et de deux autres backticks ferment immédiatement le premier *code span* (` `` `` `), si bien que `echo` sort du code et que les doubles backticks ne s'affichent pas au rendu — Spécification GFM 0.29 (`ab4c9168321505a7.txt`, règle des *code spans* : un extrait de code commence et finit par une séquence de backticks de même longueur) — Remplacer ` `` `` echo `date` `` `` ` par trois backticks à l'extérieur : `` ``` `` echo `date` `` ``` ``.

---

## Majeur

- [majeur] `lecon.mdx:9` — La phrase « Une norme commune appelée CommonMark a donc été rédigée pour unifier la syntaxe[^gfm-spec]. » extrapole au-delà de la source citée : `gfm-spec` indique que GFM est fondé sur la spécification CommonMark, mais n'explique pas pourquoi CommonMark a été rédigé — `sources.yaml` fait `f1` et page en cache `ab4c9168321505a7.txt:111-138` — Reformuler pour rester strictement fidèle à `gfm-spec` (par exemple : « GitHub s'appuie sur la norme **CommonMark** et définit un dialecte nommé **GFM**… ») ou sourcer l'historique de CommonMark.
- [majeur] `lecon.mdx:240-242` et `lecon.mdx:252-254,263` — Le mini-exercice 2 utilise des tildes (`~~~`) pour le bloc de code clôturé, alors que la leçon (`lecon.mdx:35-46`) n'enseigne que les backticks (```` ``` ````) et ne mentionne jamais `~~~` — `AGENTS.md` § 3 (éviter tout blocage non anticipé pour l'apprenant) et `lecon.mdx:41` — Soit remplacer `~~~` par ```` ``` ```` dans le mini-exercice 2 et sa solution, soit présenter brièvement les trois tildes `~~~` comme variante dans la section sur les blocs de code.

---

## Mineur

- [mineur] `lecon.mdx:116` — Dans le rendu simulé de l'Exemple 1, la ligne commence par `Lancer le site en local :`, alors que ce texte ne figure pas dans le code source Markdown de l'Exemple 1 (`lecon.mdx:91-108`) — Comparaison directe entre `lecon.mdx:91-108` et `lecon.mdx:112-120` — Retirer `Lancer le site en local : ` de la ligne 116 (ou ajouter ce texte dans l'extrait Markdown de l'Exemple 1).
- [mineur] `lecon.mdx:235,244` — La consigne du mini-exercice 2 demande de corriger quatre erreurs dont `*config*` (ligne 244), mais ne précise pas à l'apprenante que les astérisques autour de `config` doivent apparaître littéralement (sans quoi `*config*` en italique est du Markdown valide) — Lecture de `lecon.mdx:235-245` et `258,265` — Préciser dans la consigne (ligne 235) que le nom `*config*` doit garder ses astérisques visibles.
- [mineur] `assets/markdown-avance-schema.svg:32,34,38` — Trois accents français manquent dans les libellés du schéma : `5. Taches`, `Cases a cocher` et `6. Echappement` (par ailleurs la taille de texte à 360 px de large est >= 14 px : 15,6 px pour le titre et 14,4 px pour les cartes, et le contraste est suffisant) — Inspection de `assets/markdown-avance-schema.svg` — Corriger en `5. Tâches`, `Cases à cocher` et `6. Échappement`.

---

## Faits non vérifiés

- Aucun fait non vérifié : toutes les affirmations sourcées ont été contrôlées contre `sources.yaml` et les pages en cache dans `../ai-engineer-fabrication/pages/`.
