# Relecture expert — `0.2/fonctions-shell`

Relecture effectuée le 23 décembre 2026 sur `lecon.mdx`, `assets/fonctions-shell-schema.svg`, `audits/tableau-faits.md`, `sources.yaml`, `plan.yaml` et `journal.md`.

Contrôles exécutés :
- `python outils/contenu.py --lecon 0.2 fonctions-shell ../ai-engineer-fabrication/00-fondations/02-outils/04-scripts-shell/fonctions-shell/lecon.mdx --executer` : 0 bloquant, 1 alerte (`phrases-longues`).
- `python outils/production/sources.py ../ai-engineer-fabrication/00-fondations/02-outils/04-scripts-shell/fonctions-shell/` : 0 bloquant, 4 alertes (`fait-sans-renvoi` sur les mentions de date de relevé des sorties, faux positif conforme à `docs/format-contenu.md` § 3.1).
- Exécution des scripts bash (exemples 1, 2, 3, erreur 1 et mini-exercices 1, 2) sous Git Bash (`C:\Program Files\Git\bin\bash.exe`) : toutes les sorties relevées correspondent.
- Longueur : 1 432 mots hors code, balises et notes (cible : 1 200 à 2 000 mots).
- Schéma SVG : 2 519 octets (< 200 Ko), texte à 24 px sur `viewBox="0 0 600 350"` (soit 14,4 px à 360 px de large), contraste adapté sans noir ni blanc purs.

## Bloquants

Aucun défaut bloquant trouvé.

## Majeurs

- [majeur] `lecon.mdx:19,27,41` — Trois termes en gras (`paramètres positionnels`, `local`, `substitution de commande`) sont absents de `docs/glossaire.md` — `audits/tableau-faits.md` (lignes 84-88) et `journal.md` (ligne 12) confirment qu'ils n'y figurent pas encore, ce qui contrevient à `docs/guide-pedagogique.md` § 3.1 — Ajouter `local` (catégorie A), `paramètre positionnel` (catégorie B) et `substitution de commande` (catégorie B) dans `docs/glossaire.md` avant la publication du chapitre.
- [majeur] `lecon.mdx:21` — La phrase « En revanche, `$0` garde toujours le nom du script, pas celui de la fonction[^bash-functions]. » s'appuie sur `[^bash-functions]`, mais aucune citation de `sources.yaml` (ni `f4` ni `f5`) ne mentionne `$0` — `sources.yaml` ne contient aucun fait sur `$0` (`$0` est défini dans *Special Parameters* du manuel Bash, et non dans *Shell Functions*) — Ajouter la source et la citation correspondantes (section *Special Parameters* du manuel Bash) dans `sources.yaml`, puis ajuster le renvoi.
- [majeur] `lecon.mdx:47` — Dans `<Attention>`, l'affirmation « Puisque `$(ma_fonction)` tourne dans un sous-shell, toute modification d'une variable globale faite à l'intérieur est perdue à la sortie. » est un fait vérifiable sans renvoi de source — Aucun `[^...]` sur cette phrase dans `lecon.mdx:47` — Ajouter le renvoi `[^bash-command-substitution]` (ou sourcer le comportement des sous-shells dans `sources.yaml`).
- [majeur] `lecon.mdx:187,204,208,221,279` — 5 phrases dépassent la limite de 20 mots fixée par `AGENTS.md` § 5 et `docs/guide-pedagogique.md` § 2 — Relevé par `outils/contenu.py` : lignes 187 (21 mots), 204 (22 mots), 208 (22 mots), 221 (22 mots) et 279 (22 mots) — Scinder chacune de ces 5 phrases en deux phrases courtes de 20 mots au plus.

## Mineurs

- [mineur] `lecon.mdx:35` — Légère contradiction entre « Il accepte uniquement un entier entre `0` et `255` » et la phrase suivante « Si le nombre dépasse 255, bash garde seulement ses 8 bits de poids faible (modulo 256) » — `bourne-builtins` (`f12`) indique que si `n` est fourni, `return` garde ses 8 bits de poids faible (il accepte donc tout entier, positif ou négatif, et le ramène entre `0` et `255`) — Reformuler la première phrase : « Il accepte uniquement un entier et renvoie une valeur entre `0` et `255` ».
- [mineur] `lecon.mdx:165` — Dans l'Exemple 3 (`run_backup`), la commande `tar -czf "${out_dir}/${archive_name}" -C "$src_dir" .` n'a pas de garde `|| return 1` — Si `tar` échoue (dossier de sortie absent ou problème de droits), `run_backup` affiche quand même `[INFO] Sauvegarde creee...` et renvoie `0` — Ajouter `|| return 1` après la commande `tar` pour rester cohérent avec `check_source "$src_dir" || return 1`.
- [mineur] `lecon.mdx:187` — Le message d'erreur affiché dans le symptôme omet le préfixe produit par bash (`bash: return: ...` en interactif ou `<script>: line <N>: return: ...` dans un script) — Exécution sous Git Bash : `verify_bash.sh: line 80: return: kara-20261223.tar.gz: numeric argument required` — Mentionner le préfixe `bash:` (ou le format `<script>: line N:`) pour que l'apprenant reconnaisse exactement la sortie dans son terminal.
- [mineur] `lecon.mdx:65-172` — Les trois scripts d'exemple (`exemple_local.sh`, `exemple_retour.sh`, `build_coop.sh`) ne contiennent aucun commentaire dans le code — `docs/guide-pedagogique.md` § 2 recommande des exemples commentés — Ajouter 1 ou 2 commentaires courts en français dans chaque script pour guider la lecture.

## Éléments non vérifiés

- **Texte brut des pages sources (`pages/`)** : le dossier `pages/` n'existe pas dans `00-fondations/02-outils/04-scripts-shell/fonctions-shell/`, les citations de `sources.yaml` n'ont donc pas pu être comparées aux captures locales (elles restent conformes à la documentation officielle GNU Bash).
- **Rendu visuel sur la plateforme (`outils/production/visuel.py`)** : non exécuté sur cette leçon isolée avant son assemblage dans le chapitre du dépôt principal.
