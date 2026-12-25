# Relecture expert — `0.0/ouvrir-depot`

Date : 2026-12-03
Fichiers examinés : `lecon.mdx`, `assets/ouvrir-depot-schema.svg`, `sources.yaml`, `plan.yaml`, `audits/tableau-faits.md`, `00-fondations/00-preparer-son-pc/fiche.md`, `AGENTS.md`, `docs/glossaire.md`.

## Contrôles automatiques

- `python outils/contenu.py ../ai-engineer-fabrication/00-fondations/00-preparer-son-pc/04-recuperer-la-formation/ouvrir-depot/lecon.mdx --lecon 0.0 ouvrir-depot --executer` : **RÉUSSI** (0 bloquant, 2 alertes : `titre-different`, `phrases-longues`).
- `python outils/production/sources.py ../ai-engineer-fabrication/00-fondations/00-preparer-son-pc/04-recuperer-la-formation/ouvrir-depot` : **RÉUSSI** (0 bloquant, 0 alerte).
- Volume : ~1 538 mots (conforme à la fourchette 1 200–2 000 mots du guide pédagogique).
- Schéma `assets/ouvrir-depot-schema.svg` : lisible, contrastes suffisants, aucun chevauchement de texte, attributs d'accessibilité (`role="img"`, `<title>`, `<desc>`) présents et alignés avec le texte alternatif.

## Constats

- [majeur] `lecon.mdx:1` — Titre non conforme à la fiche du module (`titre-different` dans `contenu.py`) — Le titre de `lecon.mdx` (`Ouvrir la formation dans VS Code et t'y repérer : cours, exercices, solution/`) diffère de celui de `00-fondations/00-preparer-son-pc/fiche.md:61` (`Ouvrir la formation dans VS Code et t'y repérer : cours, exercices, \`solution/\``) — Aligner l'un des deux (ou retirer les backticks dans `fiche.md` / les ajouter selon la convention retenue pour les attributs MDX).
- [majeur] `lecon.mdx:40` — Généralisation inexacte sur la structure des modules — Le texte écrit « Un module comme `01-python/` contient toujours trois parties. On y trouve `fiche.md` (la vue d'ensemble), `cours/` (les chapitres du cours), et `exercices/` ». Or `AGENTS.md` § 8 indique qu'un module d'un seul chapitre utilise un fichier `cours.mdx` (sans dossier `cours/`), et les modules incluent aussi `qcm.yaml` ou `qcm/` — Remplacer « contient toujours trois parties » par « Un module à plusieurs chapitres comme `01-python/` contient notamment… » ou préciser que les modules d'un seul chapitre utilisent `cours.mdx`.
- [mineur] `lecon.mdx:16,97` — Phrases de plus de 20 mots (`phrases-longues` dans `contenu.py`) — Deux phrases dépassent la limite de 20 mots recommandée par `AGENTS.md` § 5 (« Ainsi, tu gardes sous la main `README.md`, `outils/` et tous les exercices. **Sous Windows**, regarde en bas à gauche de la barre d'état. » comptée à 23 mots par `contenu.py`, et « **Cause** : tu as ouvert VS Code depuis le menu Démarrer ou par un raccourci Windows, au lieu de lancer `code .` depuis Ubuntu. » à 22 mots) — Scinder ou raccourcir ces deux phrases sous 20 mots.
- [mineur] `lecon.mdx:28,116` — Raccourci ``Ctrl+` `` dépendant de la disposition clavier — Sur un clavier AZERTY francophone, la touche `` ` `` n'est pas directe et le raccourci par défaut du terminal intégré dans VS Code varie souvent (ex. `Ctrl+ù`) — Préciser que `Terminal > New Terminal` fonctionne sur tous les claviers et que ``Ctrl+` `` correspond à la disposition QWERTY.
- [mineur] `lecon.mdx:79` — Détails d'interface absents des citations extraites dans `sources.yaml` — La mention du bouton **Manage** dans le bandeau et du badge **Restricted Mode** en bas à gauche est techniquement exacte (vérifiée dans la documentation officielle VS Code le 3 décembre 2026), mais seule la notion de « trust banner » (`f5`) et la palette de commandes (`f6`) figurent dans les citations de `sources.yaml` — Compléter les citations dans `sources.yaml` si le circuit l'exige.
- [mineur] `lecon.mdx:27` — Fait élémentaire non sourcé dans `sources.yaml` — Le raccourci `Ctrl+S` (`Cmd+S` sur Mac) et l'indicateur de fichier non enregistré (point sur l'onglet) sont exacts techniquement, mais n'ont pas de renvoi ni de citation dans `sources.yaml` — Ajouter une source ou laisser tel quel s'agissant d'une convention élémentaire.
- [mineur] `docs/glossaire.md` (`lecon.mdx:18,26-28`) — Termes techniques absents du glossaire — `Workspace Trust`, `Explorateur` (*Explorer*) et `panneau` (*Panel*) ne figurent pas dans `docs/glossaire.md` (à noter que `barre d'état` y figure déjà sous `barre d'état (la)`) — Ajouter si pertinent les termes récurrents (`Explorateur`, `panneau`, `Workspace Trust`) dans `docs/glossaire.md`.

## Faits non vérifiés

- Exécution réelle de `code .` depuis WSL Ubuntu sur une machine Windows avec VS Code installé : vérifiée uniquement par cohérence documentaire avec la documentation officielle VS Code et les leçons précédentes du module (`cloner-depot`), non testée en session interactive Windows/WSL dans cet environnement.
