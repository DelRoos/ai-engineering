# Relecture expert — `0.0/sauvegarder`

Relecture effectuée le 3 décembre 2026 sur `00-fondations/00-preparer-son-pc/05-sauvegarder-et-verifier/sauvegarder/lecon.mdx` (1 496 mots bruts), `assets/sauvegarder-schema.svg`, `sources.yaml`, `plan.yaml` et `audits/tableau-faits.md`.

## Contrôles automatiques exécutés

- `python outils/contenu.py ../ai-engineer-fabrication/00-fondations/00-preparer-son-pc/05-sauvegarder-et-verifier/sauvegarder/lecon.mdx --lecon 0.0 sauvegarder --executer` : **0 bloquant**, **1 alerte** (`phrases-longues` : 1 phrase de 24 mots).
- `python outils/production/sources.py ../ai-engineer-fabrication/00-fondations/00-preparer-son-pc/05-sauvegarder-et-verifier/sauvegarder` : **0 bloquant**, **1 alerte** (`fait-sans-renvoi` : phrase datée/chiffrée sur les 55 Mo de `.venv`).

## Défauts relevés

### Bloquant

Aucun.

### Majeur

- [majeur] `lecon.mdx:26,43` — Offre gratuite OneDrive (5 Go) citée sans date dans le texte de la leçon — `AGENTS.md` § 6 interdit de citer une offre gratuite sans date (`(prix relevé en novembre 2026)`). La date de consultation figure uniquement en note de bas de page (`[^ms-sauvegarde-windows]`, 25 novembre 2026), pas à côté des mentions « Un compte Microsoft gratuit inclut 5 Go sur OneDrive » et « gratuit jusqu'à 5 Go ». — Ajouter la date directement dans le texte, par exemple `(offre relevée en novembre 2026)`.
- [majeur] `lecon.mdx:20` — Fait chiffré sans renvoi ni précision de périmètre — `python outils/production/sources.py` signale `fait-sans-renvoi` sur « le dossier `.venv` pèse 55 Mo (relevé le 3 décembre 2026) ». De plus, 55 Mo n'est pas la taille universelle de tout `.venv`, mais celle mesurée sur le `.venv` de départ de ce dépôt (installé avec `outils/requirements.txt`). — Préciser qu'il s'agit du `.venv` de départ de la formation (installé depuis `outils/requirements.txt`) et éviter la formulation qui déclenche l'alerte de fait non sourcé (ou renvoyer vers le relevé du chapitre précédent).
- [majeur] `lecon.mdx:33,41,56` — Instruction trompeuse pour exclure `.venv` lors d'une copie dans l'Explorateur Windows ou le gestionnaire de fichiers Linux — Copier « `ai-engineering`, sans `.venv` » (ligne 33), « `~/projets` (sans `.venv`) » (ligne 41) ou « en sautant `.venv` » (ligne 56) ne fonctionne pas tel quel : `.venv` étant à l'intérieur du dossier `ai-engineering`, copier le dossier parent copie aussi `.venv` (et provoque la lenteur décrite dans l'Erreur 2). — Expliquer le geste concret : ouvrir `ai-engineering` dans l'Explorateur et sélectionner uniquement ses dossiers de travail (ou tout sélectionner sauf `.venv`) avant de copier.

### Mineur

- [mineur] `lecon.mdx:115` — Phrase de 24 mots dépassant la limite de 20 mots (`AGENTS.md` § 5), signalée par `outils/contenu.py` : « Il vérifie ainsi que la copie est complète et lisible, puis il éjecte la clé proprement avant de la ranger hors de son sac. » — Couper en deux phrases courtes.
- [mineur] `lecon.mdx:20` — La mention `(ou ~/paquets)` n'est pas brièvement contextualisée pour quelqu'un qui relirait cette leçon isolément. — Écrire par exemple `(ou ta réserve locale ~/paquets)`.

## Points positifs

- Fidélité aux 3 sources (`ms-wsl-filesystems`, `ms-sauvegarde-windows`, `apple-time-machine`) vérifiée et exacte.
- Longueur conforme (1 496 mots bruts, cible 1 200–2 000 mots).
- Schéma `assets/sauvegarder-schema.svg` lisible, bien structuré, sans chevauchement de texte, avec `<title>` et `<desc>` accessibles.
- Consignes de sécurité présentes (ne pas mettre de mots de passe ni de clés d'API sur une clé prêtée ou un espace partagé), vérification systématique de la copie avant suppression, et existence vérifiée de `outils/requirements.txt`.

## Faits non vérifiés

- Le dossier `pages/` n'étant pas présent dans le dossier de fabrication de cette leçon, les copies locales exactes des trois pages sources n'ont pas pu être relues. Les comportements décrits (`explorer.exe .`, `\\wsl$`, Sauvegarde Windows / OneDrive 5 Go gratuits, Apple Time Machine) ont toutefois été vérifiés sur les documentations officielles Microsoft et Apple via recherche web le 3 décembre 2026.
