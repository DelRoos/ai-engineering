# Relecture expert — `0.0 / mettre-a-jour`

Date : 3 décembre 2026  
Fichiers audités :
- `lecon.mdx` (1 347 mots hors code, balises et notes)
- `assets/mettre-a-jour-schema.svg`
- `sources.yaml` et `plan.yaml`
- `audits/tableau-faits.md`

Contrôles automatiques exécutés depuis `ai-engineer/` :
- `python outils/contenu.py ../ai-engineer-fabrication/00-fondations/00-preparer-son-pc/04-recuperer-la-formation/mettre-a-jour/lecon.mdx --lecon 0.0 mettre-a-jour --executer` → `0 bloquant(s), 0 alerte(s)`
- `python outils/production/sources.py ../ai-engineer-fabrication/00-fondations/00-preparer-son-pc/04-recuperer-la-formation/mettre-a-jour` → `0 bloquant(s), 4 alerte(s)` (les 4 alertes portent sur des sorties de commande portant `(relevé le 3 décembre 2026)`).

---

## Liste des défauts

- **[bloquant] `lecon.mdx:35` (et `sources.yaml:39-42`)** — Affirmation techniquement fausse et infidèle à la source : la leçon écrit « Par défaut, Git utilise le mode « avance rapide uniquement » (`--ff-only`)[^git-doc-pull] ». — Preuve : dans `sources.yaml` (fait `f3`), la citation de `git-doc-pull` dit `"git pull --ff-only will only do \"fast-forward\" updates: it fails if your local branch has diverged from the remote branch."`, ce qui décrit l'option `--ff-only`, et non le mode par défaut de `git pull`. Vérifié le 3 décembre 2026 sur `git-scm.com/docs/git-pull` : sans option ni configuration (`pull.rebase` / `pull.ff`), `git pull` réalise un *fast-forward* si possible, mais en cas de divergence il s'arrête avec `hint: Need to specify how to reconcile divergent branches` (et si `pull.rebase` est configuré, il merge ou rebase). `--ff-only` n'est donc pas le mode par défaut. — Correction attendue : corriger `lecon.mdx:35` et `sources.yaml` (`f3`) pour expliquer que, sans configuration particulière, `git pull` n'avance proprement que si l'historique local n'a pas divergé, et qu'il s'arrête en cas de divergence (ou présenter `git pull --ff-only` comme une option explicite garantissant ce comportement).

- **[majeur] `lecon.mdx:5,11` & `audits/tableau-faits.md:30`** — Terme en gras absent du glossaire : `**git pull**` est mis en gras comme terme technique nouveau (et listé dans `plan.yaml:46` en catégorie A), mais ne figure pas dans `docs/glossaire.md` (`docs/glossaire.md:12` impose d'ajouter tout terme manquant en même temps que le cours). — Correction attendue : ajouter `git pull` à `docs/glossaire.md` ou, s'agissant d'une commande (comme `git clone`), l'écrire uniquement en code inline `` `git pull` `` sans gras.

- **[majeur] `lecon.mdx:3`** — Chiffre sans source : « recloner les 4,2 Mo ? » ne porte aucun renvoi vers une source ni date de relevé (`AGENTS.md` § 6, `docs/format-contenu.md` § 3.1). De plus, la taille du dépôt change à chaque ajout de module. — Correction attendue : supprimer ce chiffre ou le dater et le sourcer explicitement (par exemple « tout recloner » ou une taille datée et vérifiée).

- **[majeur] `lecon.mdx:57`** — Imprécision technique sur la protection de `starter/` : la leçon écrit « Le seul risque survient si le cours corrige exactement la même ligne que toi. […] Si tu touches par erreur une ligne modifiée sur GitHub, Git arrête la mise à jour. » Or `starter/` contient des fichiers suivis par Git : pour des modifications locales non commitées, Git vérifie au niveau du **fichier**, pas seulement de la ligne. Si une mise à jour sur GitHub touche n'importe quelle ligne d'un fichier de `starter/` modifié localement, `git pull` bloque. — Correction attendue : remplacer « exactement la même ligne » par « le même fichier » et préciser que cela vaut aussi si une mise à jour corrige un fichier de `starter/` où l'apprenant a déjà écrit.

- **[majeur] `lecon.mdx:45,125,135`** — Comportement et messages d'erreur cités sans date de relevé ni renvoi :
  - ligne 45 : description du format de sortie (`Fast-forward`, signes `+` et `-`) sans renvoi ni sortie relevée datée ;
  - ligne 125 : `error: Your local changes to the following files would be overwritten by merge` sans date de relevé ;
  - ligne 135 : `fatal: unable to access '...': Could not resolve host: github.com` sans date de relevé.
  — Correction attendue : reproduire ces sorties et ajouter `(relevé le …)` ou ajouter un renvoi vers la source correspondante.

- **[mineur] `lecon.mdx:129`** — Conseil incomplet pour un débutant : « Puis annule ta modification locale sur ce fichier » ne donne pas la commande (`git restore <fichier>`), alors que l'apprenant en `0.0` ne l'a pas encore vue. — Correction attendue : donner la commande exacte après la copie de sauvegarde, ou renvoyer vers GitHub Discussions avant toute annulation.

- **[mineur] `lecon.mdx:33`** — Terme non défini : « la branche principale que tu suis » emploie le terme `branche`, qui n'est défini dans `docs/glossaire.md` qu'au module `0.2`. — Correction attendue : définir brièvement « branche » ou utiliser une formulation simple (« la version principale du dépôt »).

- **[mineur] `lecon.mdx:82-90`** — L'Exemple 2 montre deux commandes (`source .venv/bin/activate` et `pip install -r outils/requirements.txt`) sans bloc de sortie `text` ni commentaire sur la sortie attendue (`docs/guide-pedagogique.md` § 1.4).

- **[mineur] `lecon.mdx:13,33,37`** — Trois phrases dépassent légèrement la limite de 20 mots du guide pédagogique § 2 (23 à 25 mots).

---

## Points conformes

- Longueur dans la cible : 1 347 mots (cible 1 200 à 2 000 mots).
- Schéma SVG (`assets/mettre-a-jour-schema.svg`) conforme : `viewBox="0 0 400 440"`, police ≥ 16 px (≥ 14 px à 360 px de large), bon contraste, `role="img"`, `<title>` et `<desc>` présents, texte alternatif complet.
- Ancrage local (Awa, Moussa, Fatou, Wi-Fi, forfait mobile), ton B1, tutoiement, aucun interdit `AGENTS.md` § 6 (pas de mentor, pas d'assistant IA en étape 0, pas de dépense).
- Licences des sources (`GPL-2.0`, `CC BY-NC-SA 3.0`) sans recopie de texte.
- Commande `git pull` hors dépôt testée localement (`git version 2.47.1.windows.1`) : retourne bien `fatal: not a git repository (or any of the parent directories): .git`.

---

## Faits non vérifiés

- Le dossier `pages/` n'existant pas dans `mettre-a-jour/`, le texte complet des pages archivées (`git-doc-pull`, `progit-distants`) n'a pas pu être consulté localement ; la vérification de `f3` a été faite par recherche web sur `git-scm.com/docs/git-pull` le 3 décembre 2026.
- Les messages d'erreur des lignes 125 (`Your local changes to the following files would be overwritten by merge`) et 135 (`Could not resolve host: github.com`), ainsi que la sortie `Fast-forward` décrite à la ligne 45, n'ont pas été reproduits en exécution directe lors de cette relecture.
