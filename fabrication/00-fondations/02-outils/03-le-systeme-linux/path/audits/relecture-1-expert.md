# Relecture expert — 0.2/path

Leçon relue : `00-fondations/02-outils/03-le-systeme-linux/path/lecon.mdx` (et `assets/path-schema.svg`, `sources.yaml`, `plan.yaml`, `journal.md`, `audits/tableau-faits.md`).

**Bilan :** 0 bloquant, 0 majeur, 6 mineurs.

---

## Bloquants

Aucun défaut bloquant.

## Majeurs

Aucun défaut majeur.

## Mineurs

- [mineur] `lecon.mdx:209` — Imprécision technique sur l'expansion des variables : la solution explique que `echo "$COOP_TEL"` affiche `+22890000000` « car `echo` est un builtin qui lit les variables du shell courant » — En Bash, le shell courant remplace `"$COOP_TEL"` par sa valeur *avant* d'exécuter la commande (un programme externe comme `/bin/echo "$COOP_TEL"` afficherait donc aussi `+22890000000`), alors que `printenv COOP_TEL` ne reçoit que le nom `COOP_TEL` et cherche dans l'environnement hérité — Remplacer l'explication par : « car le shell courant remplace `"$COOP_TEL"` par sa valeur avant d'exécuter `echo` (alors que `printenv` reçoit le nom `COOP_TEL` et cherche dans l'environnement hérité) ».
- [mineur] `assets/path-schema.svg:46-48` — Risque de débordement du texte `command not found (127)` hors de son cadre — Le texte fait 23 caractères en `monospace` à `font-size="20"` (~276 px de large), alors que le rectangle `rect` associé a `width="266"` — Réduire `font-size` à `18` ou élargir légèrement le rectangle (ou afficher `command not found` et `(code 127)` sur deux lignes).
- [mineur] `lecon.mdx:29` et `lecon.mdx:49` — Précisions spécifiques à Ubuntu rattachées à des sources GNU Bash qui ne mentionnent pas Ubuntu : valeur par défaut de `$PATH` sur Ubuntu (`[^bash-vars]`, 0 % de proximité dans `audits/tableau-faits.md`) et usage de `command_not_found_handle` par Ubuntu pour suggérer un paquet (`[^bash-search]`, absent de `f13`) — Présenter la valeur de `$PATH` comme un exemple Linux courant (« Par exemple, sous Linux, sa valeur ressemble souvent à… ») sans l'attribuer à `[^bash-vars]`, ou ajouter une source Ubuntu dédiée si l'on souhaite conserver ces précisions sourcées.
- [mineur] `lecon.mdx:9` — Renvoi imprécis : la phrase d'ouverture « Quand tu ouvres un terminal, **bash** (le shell d'Ubuntu) retient des informations sous forme de paires nom-valeur[^bash-env]. » cite `[^bash-env]`, mais `f1` dans `sources.yaml` décrit le tableau d'environnement transmis lors de l'invocation d'un programme, pas l'ouverture du terminal ni les variables shell locales (20 % de proximité dans `audits/tableau-faits.md`) — Retirer `[^bash-env]` de cette première phrase introductive et le conserver sur les phrases suivantes qui décrivent l'environnement remis aux programmes.
- [mineur] `lecon.mdx:45` — Maladresse de formulation après la présentation de `command -v` et `command -V` : « Dans les deux cas, `command -v` renvoie `0` si la commande existe, et une erreur sinon » — D'après `f15` et `f16`, les « deux cas » renvoient aux options `-v` et `-V` de `command` — Écrire : « Dans les deux cas (`-v` et `-V`), `command` renvoie `0` si la commande existe, et une valeur non nulle sinon[^bash-builtins]. »
- [mineur] `docs/glossaire.md` et `00-fondations/02-outils/fiche.md:126` — Suivi du glossaire : les termes nouveaux `builtin` (catégorie A) et `variable shell` (catégorie B), correctement notés dans `plan.yaml` et `journal.md`, devront être ajoutés à `docs/glossaire.md` lors de l'intégration au dépôt principal. Par ailleurs, `fiche.md:126` classe `variable d'environnement` en catégorie A alors que `docs/glossaire.md:469` et `lecon.mdx:13` appliquent la catégorie B.

---

## Contrôles effectués

- **Exécution des exemples** : les 3 blocs `bash` de `lecon.mdx` ont été exécutés via `C:\Program Files\Git\bin\bash.exe` ; toutes les sorties correspondent à celles affichées dans la leçon.
- **Longueur et lisibilité** : ~1 731 mots dans `<Notion>` hors code et notes (cible : 1 200 à 2 000 mots) ; aucune phrase > 20 mots (la seule détectée à 21 tokens contient la puce `-`).
- **Format MDX et schéma** : balises MDX correctement espacées, aucun `<` ou `{` nu hors code, `assets/path-schema.svg` pèse 4 274 octets (< 200 Ko) et respecte les contrastes sur fond clair/sombre.

## Faits non vérifiés dans `sources.yaml`

- `lecon.mdx:29` : valeur typique de `$PATH` sur Ubuntu (`/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin`).
- `lecon.mdx:49` : utilisation de `command_not_found_handle` par Ubuntu pour suggérer un paquet.
