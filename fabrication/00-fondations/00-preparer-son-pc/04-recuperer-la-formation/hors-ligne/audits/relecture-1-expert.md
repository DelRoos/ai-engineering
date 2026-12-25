# Relecture expert — `0.0/hors-ligne`

- **Leçon** : `00-fondations/00-preparer-son-pc/04-recuperer-la-formation/hors-ligne/lecon.mdx`
- **Date** : 3 décembre 2026
- **Verdict** : **0 bloquant**, **0 majeur**, **4 mineurs**. La leçon est techniquement exacte, fidèle au programme et aux contraintes du dépôt (`AGENTS.md`, `docs/format-contenu.md`), bien sourcée et adaptée au public débutant.

## Contrôles automatiques exécutés

- `python outils/contenu.py ../ai-engineer-fabrication/00-fondations/00-preparer-son-pc/04-recuperer-la-formation/hors-ligne/lecon.mdx --lecon 0.0 hors-ligne --executer` → **RÉUSSI : 0 bloquant(s), 0 alerte(s)**.
- `python outils/production/sources.py ../ai-engineer-fabrication/00-fondations/00-preparer-son-pc/04-recuperer-la-formation/hors-ligne` → **RÉUSSI : 0 bloquant(s), 4 alerte(s)** (toutes liées à des mesures locales datées sur le PC de rédaction ou à la section `À retenir`, sans gravité).
- `pip --version` (`25.1.1`), `pip cache dir` et `pip download --help` exécutés localement ; vérification des chemins de cache par défaut et des options de téléchargement multi-plateforme sur la documentation officielle `pip.pypa.io` le 3 décembre 2026.

## Constats

### Bloquants

Aucun.

### Majeurs

Aucun.

### Mineurs

- [mineur] `assets/hors-ligne-schema.svg:16,25` — Commandes incomplètes ou simplifiées par rapport au dépôt dans le schéma récapitulatif — Ligne 16 indique `pip install -r requirements.txt` alors que le fichier du dépôt est `outils/requirements.txt` ; ligne 25 indique `pip install --no-index -f ~/paquets` sans package ni `-r ...` (or `pip install --no-index -f ~/paquets` seul échoue avec `ERROR: You must give at least one requirement to install`). — Préciser `outils/requirements.txt` (ligne 16) et ajouter `...` ou `-r outils/requirements.txt` (ligne 25, en ajustant si besoin la taille de police pour ne pas dépasser du cadre).
- [mineur] `lecon.mdx:134` — Préfixe `**Correction** :` manquant dans le troisième bloc `<Erreur>` — Les deux premiers blocs `<Erreur>` (lignes 114 et 124) suivent exactement le triptyque `**Symptôme** :` / `**Cause** :` / `**Correction** :`, mais ligne 134 commence directement par `Dans Windows, marque le réseau...`. — Ajouter `**Correction** : ` au début de la ligne 134.
- [mineur] `sources.yaml` / `lecon.mdx:22,51` — Faits exacts mais citations non extraites dans `sources.yaml` — Les chemins de cache (`~/.cache/pip` sous Linux/WSL et `~/Library/Caches/pip` sur Mac, ligne 22) ainsi que la contrainte de plateforme/version Python pour `pip download` (ligne 51) portent bien les renvois `[^pip-caching]` et `[^pip-download]` et sont conformes à la documentation officielle `pip.pypa.io` (vérifié le 3 décembre 2026), mais n'apparaissent pas dans `sources.yaml` (d'où une proximité de 0 % dans `audits/tableau-faits.md`). — Ajouter les deux extraits correspondants dans `sources.yaml` si l'on souhaite garder une traçabilité à 100 % dans `tableau-faits.md`.
- [mineur] `lecon.mdx:134` — Introduction tardive de `**hors ligne** (*offline*)` — L'expression est mise en forme comme un terme B du glossaire à la toute fin de la dernière erreur, alors que « hors ligne » est déjà employé dès le titre et tout au long de la leçon sans `(*offline*)` et n'est pas présent dans `docs/glossaire.md`. — Retirer le gras et `(*offline*)` à la ligne 134 (ou l'introduire à la première occurrence et l'ajouter au glossaire si jugé utile).

## Faits non vérifiés

- **Mesures locales du 3 décembre 2026** : le poids du cache `pip` après installation de `outils/requirements.txt` (`21 Mo`, ligne 22) et la taille d'un clonage du dépôt (`4,2 Mo`, ligne 57) n'ont pas été re-mesurés dans un environnement Linux/WSL vierge.
- **Captures locales `pages/`** : le dossier `pages/` étant absent de `hors-ligne/`, la fidélité aux sources `pip-caching`, `pip-download` et `pip-install` a été vérifiée directement sur la documentation en ligne `pip.pypa.io` le 3 décembre 2026.
