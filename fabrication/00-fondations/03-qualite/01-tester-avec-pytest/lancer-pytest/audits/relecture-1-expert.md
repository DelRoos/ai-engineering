# Relecture expert : 0.3 / ch. 1 / `lancer-pytest` (27 décembre 2026)

**Verdict : 0 bloquant, 4 majeurs, 9 mineurs.** Commandes, codes de sortie et solutions sont justes. Le point à corriger d'abord est l'explication de `--lf` : les sorties montrées dans la leçon la contredisent.

Fichier visé, sauf mention contraire : `fabrication/00-fondations/03-qualite/01-tester-avec-pytest/lancer-pytest/lecon.mdx`

## Ce que j'ai rejoué
- **Conditions** : fichiers extraits de la leçon, dossier neuf, Python 3.14.8, pytest 9.0.3, `COLUMNS=80`, sur macOS.
- **Sorties** : tous les blocs `text` sont conformes, aux durées près.
- **Codes de sortie** : 0, 1, 2 (import raté), 4 (node id faux, fichier absent, option inconnue, `-k` sans guillemets) et 5 (`-k plafond`) sont conformes.
- **Mini-exercice 1** : 1, 3 et 3 tests, conforme. `minimum and rounding` ne choisit rien (code 5).
- **Mini-exercice 2** : `1 passed`, puis `1 failed, 6 passed` (code 1), puis `1 passed` et `7 passed`, conforme.
- **`pytest` seul** : il marche dans le dossier plat. Avec `tests/`, il échoue à l'import, alors que `python -m pytest` réussit.
- **Contrôle automatique** : `contenu.py --lecon 0.3 lancer-pytest --executer` donne 0 bloquant, 0 alerte. Longueur : environ 1 750 mots selon mon comptage.

## Bloquants
Aucun.

## Majeurs

- **[majeur] lecon.mdx:196 — « Pytest note les échecs du dernier lancement » est faux dans l'exemple même.**
  - Preuve dans la leçon : le dernier lancement avant `--lf` est `-x` (l. 233, `1 failed, 2 passed`). Pourtant `--lf` affiche `rerun previous 2 failures` (l. 246).
  - Preuve par exécution : après `-q` puis `-x`, `.pytest_cache/v/cache/lastfailed` contient encore les deux tests. Un test non relancé garde son état ; il sort de la liste quand il réussit (code de `LFPlugin.pytest_runtest_logreport`).
  - Conséquence : avec `-x` seul dès le départ, le fichier ne contient que `test_minimum`, et `--lf` ne relance qu'**un** test. L'échec du reçu reste caché.
  - Correction :
    - l. 196 : « Pytest garde la liste des échecs connus dans `.pytest_cache`. Un test en sort quand il réussit. »
    - Après l. 252 : expliquer que les 2 tests viennent du lancement complet du début, et qu'après un `-x` seul `--lf` n'en connaîtrait qu'un.
    - La page source dit « failures from the last pytest invocation » : présenter la nuance comme un relevé, sans renvoi.
    - Ajuster aussi l'affirmation de f14 dans `sources.yaml` (« échecs du dernier lancement »). L. 364, « les derniers échecs », peut devenir « les échecs connus ».

- **[majeur] lecon.mdx:105 et `assets/lancer-pytest-schema.svg` (boîte 2 et `desc`) — `--lf` est placé à l'étape 2, « Choix », alors qu'il agit ici pendant la collecte.**
  - Preuve dans la leçon : `--lf` affiche `collected 2 items` (l. 245), sans `deselected`. `-k` affiche `collected 6 items / 4 deselected / 2 selected` (l. 170).
  - Autre preuve : au mini-exercice 2, `--lf` affiche `collected 1 item` et `(skipped 1 file)`. Le code `LFPluginCollWrapper` filtre bien les fichiers à la collecte.
  - Correction : mettre `--lf` dans la boîte 1 avec `fichier, fichier::test`, et garder `-k` seul en boîte 2. Aligner le texte alternatif, le `desc` et `plan.yaml`. Ajouter une phrase après l. 252 : « `collected 2 items` : pytest n'a retenu que les échecs connus. »

- **[majeur] lecon.mdx:9-17 — la préparation du dossier ne suit pas les règles communes, et une lectrice seule peut se bloquer.**
  - `code .` manque, comme la consigne de créer les fichiers dans ce dossier, de les enregistrer et de revenir au terminal où `.venv` est activé. Les leçons 1 et 2 le font.
  - « choisis un autre nom » ne précise pas « dans `mkdir` **et** dans `cd` ».
  - Les messages d'un `.venv` non activé manquent (règle 7) : `Command 'python' not found` et `No module named pytest`, sans rien installer, puis relancer `source`.
  - Correction : reprendre le paragraphe des leçons 1 et 2.

- **[majeur] lecon.mdx:37-51 et 75-92 — `receipt.py` et `test_receipt.py` reprennent deux noms de la leçon 2 avec un autre contenu.**
  - Preuve : le mini-exercice 2 de `premier-test` (l. 315-335) crée `receipt.py` avec `total_to_pay`. L'ajout des règles communes interdit de réutiliser ce nom.
  - Risque : une apprenante qui reprend son ancien fichier obtient un `ImportError` sur `build_receipt`.
  - Correction : renommer, par exemple en `ticket.py`, `test_ticket.py` et `build_ticket`. Les tests, `-k "… not receipt"`, la faute `recipt`, les deux mini-exercices, le tableau et tous les relevés sont touchés : tout est à relever de nouveau, car largeurs et troncatures changent. Si le mainteneur préfère garder le nom, dire au moins : « Ce `receipt.py` est différent de celui de la leçon précédente. »

## Mineurs

- **[mineur] lecon.mdx:270-275 — le code `2` manque dans le tableau**, alors que la leçon le montre l. 301. Correction : ajouter la ligne « `2` | Lancement interrompu, par exemple par une erreur de collecte | Lis la ligne `E` ».
- **[mineur] lecon.mdx:301 — condition perdue sur le code `2`.** La page dit « interrupted **by the user** » ; le doute est au journal mais pas dans la leçon. Correction : « La documentation le réserve à un arrêt par l'utilisateur[^pytest-codes] ; notre relevé montre qu'une erreur de collecte le donne aussi. »
- **[mineur] lecon.mdx:301 — définition trop étroite d'un test échoué** : « sa vérification n'est pas passée ». La solution l. 354 montre un échec par `ValueError`, sans `assert` faux. Correction : « … a tourné, mais une vérification fausse ou une erreur l'a arrêté ».
- **[mineur] lecon.mdx:117-137 — les durées ne sont pas signalées comme variables.** J'obtiens 0.06s et 0.08s au lieu de 0.03s et 0.01s. Correction : une phrase après le premier bloc. Le bloc `-q` (l. 134-137) n'a pas non plus de date de relevé.
- **[mineur] lecon.mdx:323 et 329 — deuxième réponse défendable.** `-k fees` lance les mêmes 3 tests, et la leçon vient de l'enseigner l. 188. Correction : imposer `not` dans la consigne, ou accepter `-k fees` dans la solution en disant pourquoi `not receipt` reste juste si un troisième fichier arrive.
- **[mineur] lecon.mdx:98 et 149 — glossaire.** « collecte » et « node id » sont absents de `docs/glossaire.md`. Les deux entrées proposées au journal sont correctes : les ajouter à l'intégration. Les autres termes signalés par `tableau-faits.md` sont de simples mises en relief.
- **[mineur] lecon.mdx:99 — « filtre » n'est pas défini.** Correction : « un filtre, c'est-à-dire une option comme `-k` ».
- **[mineur] lecon.mdx:96 — « il ne court pas tout de suite » est obscur.** Correction : « il ne lance pas les tests tout de suite ».
- **[mineur] `assets/lancer-pytest-schema.svg` — cases translucides (`fill-opacity="0.1"`) et texte gris moyen `#64748b`.** Les règles demandent des textes foncés sur des cases claires opaques. La lisibilité reste correcte : 22 px dans le SVG, soit environ 16 px à 360 px de large. Correction : fonds opaques clairs et texte plus foncé, en même temps que le déplacement de `--lf`.

## Écarts avec « Ajouts en cours de chapitre »
- `code .` et enregistrement des fichiers : absents (majeur).
- Changer le nom dans `mkdir` et dans `cd` : absent (majeur).
- `receipt.py` : réutilisé (majeur).
- Schéma opaque à texte foncé : non suivi (mineur).
- Salif, client de la plainte des 21 000 FCFA : pas de contradiction. Il apparaît ici avec 1 000 FCFA, comme dans les données communes.
- Mention « système et dossier adaptés à Ubuntu » : sans objet, aucun chemin ni plateforme n'est montré.

## Fidélité aux sources, sécurité, licences
- Les 17 lignes du tableau des faits sont fidèles, sauf la ligne 17 (code `2`, voir plus haut). Pour les lignes 7 et 9, à 0 % de proximité, f12 et f8 prouvent bien les phrases.
- L. 196, la phrase sur `.pytest_cache` s'appuie sur f16, et le renvoi arrive à la phrase suivante du même paragraphe : acceptable.
- L. 268, le rappel du chapitre 10 du module 0.2 est exact (l. 1115 de ce chapitre).
- Aucune commande dangereuse, aucun secret, aucun téléchargement. Je n'ai pas repéré de recopie de source, sans lancer de contrôle de copie.

## Non vérifié
- Le comportement sous Ubuntu (WSL) : tout a été rejoué sur macOS.
- Le texte de `Command 'python' not found` sous Ubuntu, repris des règles communes.
- Le rendu du schéma dans la plateforme : j'ai regardé une image du SVG coupée après la troisième boîte ; la quatrième est contrôlée dans le code seulement.
- Les pages en ligne de pytest : j'ai utilisé les copies de `fabrication/pages/`, sans nouvelle recherche web.

Fichiers du rejeu : `/private/tmp/claude-501/s/905996829603/scratchpad/ch1/expert-lancer-pytest/`. La leçon n'a pas été modifiée.
