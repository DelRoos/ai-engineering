# Relecture expert — `0.0 / installer-outils`

- **Leçon relue** : `00-fondations/00-preparer-son-pc/04-recuperer-la-formation/installer-outils/lecon.mdx`
- **Date** : 3 décembre 2026
- **Contrôles automatiques** :
  - `python outils/contenu.py .../lecon.mdx --lecon 0.0 installer-outils --executer` : **RÉUSSI** (0 bloquant, 0 alerte)
  - `python outils/production/sources.py .../installer-outils` : **RÉUSSI** (0 bloquant, 3 alertes `fait-sans-renvoi` sur les relevés datés du 3 décembre 2026 — faux positifs attendus pour des relevés directs)
- **Longueur** : 1 494 mots de prose (cible : 1 200 à 2 000 mots), aucune phrase supérieure à 22 mots.

---

## Bilan

- **Bloquants** : 0
- **Majeurs** : 3
- **Mineurs** : 4

---

## Défauts relevés

### Majeurs

- [majeur] `lecon.mdx:3, 9, 11, 48, 61, 157, 168` — **Non-conformité au glossaire (`paquet` vs `package`)** — `docs/glossaire.md` (lignes 61 et 101) réserve `paquet` aux paquets Linux installés avec `apt` et impose **`package`** (catégorie A, en anglais) pour le code Python installé avec `pip` (« Pour le code Python installé avec pip, voir « package » »). Or la leçon emploie partout « paquets » (« paquets externes », « paquets Python », « liste des paquets ») et ne définit pas `**package**` à sa première apparition (`docs/guide-pedagogique.md` § 3.1). — **Correction attendue** : remplacer « paquet(s) » par « package(s) » partout où il s'agit de bibliothèques Python installées avec `pip`, et mettre `**package**` en gras avec une courte définition à sa première apparition (ligne 9).

- [majeur] `lecon.mdx:129` — **Fait vérifiable sans renvoi (`externally-managed-environment`)** — L'affirmation « Ubuntu bloque `pip` hors environnement virtuel pour protéger le Python du système » est un fait vérifiable sans renvoi `[^...]`. De plus, ce comportement vient de la PEP 668 (fichier `EXTERNALLY-MANAGED`) adoptée sur les versions récentes d'Ubuntu (23.04 et suivantes). — **Correction attendue** : ajouter une source officielle (PEP 668 ou documentation Python/Ubuntu) dans `sources.yaml` et un renvoi `[^...]` à la ligne 129, et préciser « Les versions récentes d'Ubuntu bloquent `pip`… ».

- [majeur] `assets/installer-outils-schema.svg:33-34` — **Lisibilité du schéma : débordement probable du texte à droite** — Le SVG a un `viewBox="0 0 400 520"` et les cadres ont `x="20"` et `width="360"` (bord droit à `x=380`). À la ligne 33, `pip install -r outils/requirements.txt` (38 caractères en `ui-monospace, monospace` gras à `font-size="16"`, commençant à `x="34"`) mesure environ `365 px` et atteint `x ≈ 399`, ce qui dépasse le bord droit du cadre (`380`) et frôle le bord du `viewBox` (`400`). La ligne 34 (`pytest, ruff, PyYAML, jsonschema dans .venv`, 43 caractères à `font-size="16"`) est également très proche du bord droit. — **Correction attendue** : élargir le `viewBox` et les rectangles (par exemple `viewBox="0 0 440 520"` et `width="400"`) ou réduire `font-size` à `14` pour les commandes longues afin de conserver une marge confortable à droite.

### Mineurs

- [mineur] `lecon.mdx:48` — **Terme technique non défini à la première apparition (`PyPI`)** — `PyPI` est cité sans être développé (*Python Package Index*) ni expliqué en une phrase (« depuis le dépôt officiel PyPI »), contrairement à `docs/guide-pedagogique.md` § 3. — **Correction attendue** : écrire par exemple « depuis le dépôt officiel **PyPI** (*Python Package Index*, le catalogue public des packages Python) » et ajouter `PyPI` à `docs/glossaire.md` si le terme est repris ailleurs.

- [mineur] `lecon.mdx:26` — **Terme `ensurepip` peu explicité pour un débutant** — « Il lance ensuite `ensurepip` pour y installer `pip` automatiquement » : pour Awa au module 0.0, préciser de quoi il s'agit évite une confusion avec une commande à taper. — **Correction attendue** : écrire « son module interne `ensurepip` ».

- [mineur] `lecon.mdx:141` — **Précaution sur `rm -rf .venv`** — Pour un débutant sous Ubuntu, `rm -rf` est une commande irréversible en cas d'erreur de frappe ou de mauvais dossier. — **Correction attendue** : rappeler de vérifier le dossier courant avec `pwd` avant de lancer `rm -rf .venv`.

- [mineur] `lecon.mdx:15` et `assets/installer-outils-schema.svg:3` — **Légère divergence entre la description textuelle et le SVG** — Le texte alternatif parle d'une flèche `« python3 -m venv .venv »` et d'une deuxième flèche `« source .venv/bin/activate »`, alors que dans le SVG ces commandes sont les titres des blocs et les flèches sont de simples connecteurs sans texte. — **Correction attendue** : ajuster la formulation du `alt` et de `<desc>` (« Un bloc `python3 -m venv .venv`… suivi d'une flèche vers le bloc `source .venv/bin/activate`… »).

---

## Faits non vérifiés

- **Relevés sur machine Ubuntu WSL** (`lecon.mdx:61, 82-85`) : le poids exact de `.venv` sur disque (55 Mo le 3 décembre 2026) et les sorties exactes de `python --version` (`Python 3.14.4`) et `pip --version` (`pip 25.1.1`) n'ont pas été reproduits sur Ubuntu WSL depuis ce poste Windows. Les quatre dépendances et versions listées dans `Successfully installed` (`PyYAML-6.0.2`, `jsonschema-4.26.0`, `pytest-9.0.3`, `ruff-0.17.6`) ont bien été vérifiées dans `outils/requirements.txt`.
- **Pages locales `pages/`** : le dossier `pages/` n'est pas présent dans le répertoire de la leçon ; la vérification de fidélité s'est appuyée sur `audits/tableau-faits.md` et `sources.yaml` (dont les versions `Python 3.15.2` et `Python 3.14.4` ont été confirmées cohérentes pour décembre 2026 via recherche web).
