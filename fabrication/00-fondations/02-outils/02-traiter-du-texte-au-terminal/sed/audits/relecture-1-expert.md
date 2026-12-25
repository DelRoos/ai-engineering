# Relecture expert — `0.2/sed` (étape 8)

Leçon relue : `00-fondations/02-outils/02-traiter-du-texte-au-terminal/sed/lecon.mdx`
Schéma relu : `00-fondations/02-outils/02-traiter-du-texte-au-terminal/sed/assets/sed-schema.svg`
Outils exécutés :
- `python outils/contenu.py ..\ai-engineer-fabrication\00-fondations\02-outils\02-traiter-du-texte-au-terminal\sed\lecon.mdx --lecon 0.2 sed --executer` → **RÉUSSI : 0 bloquant(s), 1 alerte(s)** (`phrases-longues` : 13 phrases > 20 mots)
- `python outils/production/sources.py ..\ai-engineer-fabrication\00-fondations\02-outils\02-traiter-du-texte-au-terminal\sed` → **RÉUSSI : 0 bloquant(s), 6 alerte(s)** (faux positifs sur les lignes « Sortie relevée le 23 décembre 2026 »)
- Exécution directe des commandes de la leçon sous Git Bash (`sed (GNU sed) 4.9`) : toutes les sorties relevées dans `lecon.mdx` correspondent exactement aux sorties réelles.

## Constats par gravité

### Bloquant

Aucun bloquant.

### Majeur

- [majeur] `lecon.mdx:36` — Affirmation sur GNU `sed` sourcée par une page macOS — La phrase « Sur macOS (et dans `s///` sous GNU `sed`), les flags `i` et `I` jouent ce rôle[^ss64-mac-sed]. » renvoie à `ss64-mac-sed` (`ae1296bc965d72dd.txt`), qui ne documente que `BSD sed` sur macOS. Dans `ss64-bash-sed` (`02f33859c8381a10.txt`, fait `f15`), seul le flag `I` est mentionné comme extension GNU. Bien que `i` fonctionne effectivement dans `s///` sous GNU `sed` 4.9 (vérifié à l'exécution avec `sed 's/karite/karité/gi'`), la partie `(et dans s/// sous GNU sed)` n'est pas couverte par la source citée ni par `sources.yaml`. — Ajouter une source GNU `sed` qui documente `i` dans `s///` (ou limiter le renvoi `[^ss64-mac-sed]` à macOS).

- [majeur] `lecon.mdx:9`, `lecon.mdx:18`, `lecon.mdx:32` — Renvois `[^posix-sed]` sans fait correspondant dans `sources.yaml` et qualificatif non sourcé — Les lignes 9 (« envoie le résultat sur la sortie standard (**stdout**)[^posix-sed] »), 18 (« Il affiche seulement le texte transformé à l'écran[^posix-sed] ») et 32 (« La commande la plus courante de `sed` est la substitution `s`[^posix-sed] ») renvoient à `posix-sed`, alors que `sources.yaml` n'extrait de `posix-sed` que `f12` (délimiteur) et `f13` (`&`). Si l'écriture sur `stdout` par défaut figure bien dans `5e6480c4fb766a32.txt` (section `STDOUT` et `DESCRIPTION`), elle manque dans `sources.yaml` (d'où une proximité de 0 à 20 % dans `audits/tableau-faits.md`). De plus, « la commande la plus courante » (ligne 32) est un jugement absent des sources. — Extraire les faits correspondants depuis `posix-sed` dans `sources.yaml` (ou renvoyer à `man-sed`) et reformuler la ligne 32 de façon neutre (ex. « La commande de substitution `s` permet de remplacer du texte »).

- [majeur] `lecon.mdx:9`, `lecon.mdx:13`, `lecon.mdx:40` (et `audits/tableau-faits.md:94-105`) — Termes techniques nouveaux en gras absents du glossaire — Les trois termes du `<Vocabulaire>` (`stream editor`, `pattern space`, `délimiteur`), mis en gras dans le corps du texte, ne figurent pas dans `docs/glossaire.md` (contrairement à `stdin`, `stdout`, `pipe`, `flag` et `adresse` qui y sont présents). — Ajouter `stream editor`, `pattern space` et `délimiteur` dans `docs/glossaire.md`.

### Mineur

- [mineur] `lecon.mdx` (notamment lignes 24, 32, 40, 42, 54, 66, 219) — Phrases dépassant 20 mots — `outils/contenu.py` relève 13 phrases de plus de 20 mots, alors que `AGENTS.md` § 5 demande des phrases courtes de 20 mots au plus. — Scinder les phrases signalées en phrases plus courtes.

- [mineur] `lecon.mdx:66`, `lecon.mdx:219` — Environnements ajoutés sous le renvoi `[^man-sed]` — Les précisions `(Ubuntu, WSL, Git Bash)` et `(Linux, WSL, Git Bash)` apparaissent dans des phrases sourcées par `[^man-sed]`, alors que la page de manuel Ubuntu ne mentionne ni WSL ni Git Bash (même si ces environnements utilisent bien GNU `sed`). — Reformuler pour ne pas attribuer la liste des environnements à `man-sed`.

- [mineur] `assets/sed-schema.svg:36-48` — Simplification du cycle pour la commande `d` — Le schéma enchaîne systématiquement `4. Commande (s/// | d | p)` vers `5a. stdout (défaut)`. Dans les faits (`man-sed`, `f6`), la commande `d` vide le *pattern space* et passe au cycle suivant sans afficher la ligne sur `stdout`. Le schéma reste clair et adapté à ce niveau d'introduction, mais une courte mention indiquant que `d` saute l'affichage éviterait toute ambiguïté.

## Faits non vérifiés

- Le comportement de `BSD sed` sur macOS (`sed -i ''`, `sed -i '.bak'`, flags `i` et `I`) n'a pas pu être exécuté directement sur cet environnement Windows ; il a été vérifié uniquement d'après la page source archivée `ss64-mac-sed` (`ae1296bc965d72dd.txt`).
