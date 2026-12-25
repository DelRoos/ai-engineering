# Relecture expert — `0.2/jq`

Date : 23 décembre 2026
Fichiers relus : `lecon.mdx`, `assets/jq-schema.svg`, `sources.yaml`, `plan.yaml`, `audits/tableau-faits.md`, `journal.md`.

## Synthèse

- **Longueur** : ~1 525 mots (hors code, balises et notes), conforme à la cible de 1 200 à 2 000 mots.
- **Phrases** : toutes les phrases de prose font 20 mots ou moins.
- **Exactitude technique** : les filtres (`.`, `.champ`, `.[0]`, `.[]`, `|`, `select(...)`, `length`, `-r`) et les sorties des exemples sont conformes au manuel officiel `jq 1.8`.
- **Glossaire** : les 3 termes en gras (`JSON`, `null`, `pretty-print`) sont absents de `docs/glossaire.md` mais documentés comme propositions dans `journal.md`.
- **Défauts relevés** : 0 bloquant, 4 majeurs, 4 mineurs.

---

## Défauts relevés

- [majeur] `lecon.mdx:27` — Faits vérifiables sans renvoi : les deux phrases « Un indice négatif comme `.[-1]` part de la fin du tableau et lit le dernier élément. Si tu demandes un indice qui dépasse la taille du tableau, `jq` renvoie `null`. » ne portent pas de renvoi vers leur source — Preuve : manuel `jq 1.8` (`pages/129821f017ffc911.txt`, lignes 647-648 et 668-676) — Correction attendue : ajouter `[^jq-manual]` en fin de phrase.

- [majeur] `lecon.mdx:29` — Fait vérifiable sans renvoi : « Sur un objet, `.[]` renvoie toutes ses valeurs les unes après les autres. » ne porte pas de renvoi vers sa source — Preuve : manuel `jq 1.8` (`pages/129821f017ffc911.txt`, lignes 772-773 : *« You can also use this on an object, and it will return all the values of the object. »*) — Correction attendue : ajouter `[^jq-manual]` en fin de phrase.

- [majeur] `lecon.mdx:37` — Fait vérifiable sans renvoi : « Elle compte les éléments d'un tableau ou les paires d'un objet. » ne porte pas de renvoi vers sa source — Preuve : manuel `jq 1.8` (`pages/129821f017ffc911.txt`, lignes 1428-1430) — Correction attendue : ajouter `[^jq-manual]` en fin de phrase.

- [majeur] `assets/jq-schema.svg:34-37` — Défaut de flux dans le schéma : le bloc `| .champ / length` (« extraire ou compter ») n'est relié par aucune flèche au reste du traitement (ni depuis `.[] / .[0]` ou `| select`, ni vers `stdout`) — Preuve : lecture directe de `assets/jq-schema.svg` (seule une flèche relie `.[] / .[0]` à `| select`, puis une flèche part du bord du grand bloc `jq '...'` vers `stdout`) — Correction attendue : relier explicitement `| select` (ou `.[] / .[0]`) à `| .champ / length` par une flèche, et montrer la continuité jusqu'à `stdout`.

- [mineur] `sources.yaml:55-108` (`f6`, `f7`, `f8`, `f13`, `f16`) — Citations incomplètes dans `sources.yaml` : les affirmations contiennent des faits exacts présents dans les pages en cache mais absents du champ `citation` (ex. `.["foo$"]` pour `f6`, indices négatifs pour `f7`, valeurs d'un objet pour `f8`, chaîne/objet/`null`/booléen pour `f13`, `64,2 ko` et `113,0 ko` pour `f16`) — Preuve : `pages/129821f017ffc911.txt` (lignes 521-525, 647-648, 772-773, 1419-1434) et `pages/7afd71ef94d123b5.txt` (lignes 151-153) — Correction attendue : compléter les champs `citation` dans `sources.yaml` avec les extraits exacts correspondants.

- [mineur] `lecon.mdx:9` — Renvoi absent sur la première phrase chiffrée : « Sur Ubuntu 24.04 (`amd64`), le paquet pèse 64,2 ko à télécharger. » ne porte pas le renvoi `[^ubuntu-pkg-jq]` (placé uniquement sur la phrase suivante) — Preuve : `docs/format-contenu.md` § 3.1 (« Chaque fait vérifiable […] porte un renvoi ») — Correction attendue : ajouter `[^ubuntu-pkg-jq]` à la première phrase ou fusionner les deux phrases.

- [mineur] `lecon.mdx:148` — Imprécision technique dans `<Erreur>` : `bash: .produit: command not found` est décrit comme une « erreur de syntaxe », alors qu'il s'agit d'une erreur de commande introuvable ; de plus, exécuter `jq .[] | .produit lots.json` laisse `jq .[]` sans argument fichier en attente sur `stdin` — Preuve : comportement standard de `bash` avec un pipe `|` — Correction attendue : parler d'« une erreur comme `bash: .produit: command not found` » (sans « erreur de syntaxe ») et illustrer par exemple avec `cat lots.json | jq .[] | .produit` ou `jq '.[]' | .produit lots.json` pour éviter le blocage sur `stdin`.

- [mineur] `assets/jq-schema.svg:24-37` — Taille de texte inférieure à 14 px sur mobile : avec `viewBox="0 0 560 230"`, les textes en `font-size="18"`, `19` et `20` s'affichent entre `11,6 px` et `12,9 px` sur un écran de `360 px` de large — Preuve : `docs/guide-pedagogique.md` § 1.7 (« texte de 14 px au moins une fois réduit ») — Correction attendue : passer ces textes à `22 px` minimum (ou réduire la largeur du `viewBox`).

---

## Faits non vérifiables (ou non exécutables localement)

- `lecon.mdx:162` — Le message d'erreur exact `jq: error (at lots.json:1): Cannot index array with string "produit"` n'a pas pu être vérifié par exécution (`jq` absent sur ce PC Windows) et ne figure pas littéralement dans le manuel `jq 1.8` (`pages/129821f017ffc911.txt`).
- `lecon.mdx:55-142` — Les sorties des commandes `jq` des exemples 1, 2 et 3 n'ont pas pu être exécutées localement (`jq` absent sur ce PC Windows), bien que leur conformité ait été vérifiée par lecture du manuel `jq 1.8`.
