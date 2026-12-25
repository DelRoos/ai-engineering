# Journal de production — `0.2/tr-head-tail`

## Plan

- **Décisions** : centrer la leçon sur trois outils complémentaires du quotidien (`tr`, `head`, `tail`) sur le fil rouge de la coopérative de karité de Kara (`ventes.csv`, `lots.txt`, `sync.log`). Insister sur le fait que `tr` lit uniquement `stdin`, sur ses options `-d` et `-s`, sur sa limite avec les caractères multi-octets UTF-8, et sur `head -n`, `tail -n`, `tail -n +2` et `tail -f` (`--follow=name` / `-F`).
- **Écarté** : les options rares de `tr` (`-t`) ou de `tail` (`--pid`, `--max-unchanged-stats`), ainsi que `sed` et `awk` qui ont leurs propres leçons dans le chapitre 2.
- **Doutes** : aucun bloc Python dans cette leçon (commandes `bash` uniquement), toutes les sorties ont été relevées sur un dossier de test réel via Git Bash (GNU coreutils `tr`, `head`, `tail` 8.32) le 18 décembre 2026.

## Rédaction

- **Structure** : Problème (fil rouge Koffi & Aïcha à Lomé/Kara) -> Mécanisme `tr` (`stdin`, table de correspondance, `-d`, `-s`, `-c`, limite UTF-8) -> Mécanisme `head` et `tail` (`-n`, `-n +2`, `-q`, `-c`, `tail -f`, `--follow=name`/`-F`) -> Analogie de l'atelier de Kara et sa limite -> Schéma SVG (`assets/tr-head-tail-schema.svg`) -> 3 exemples progressifs -> 2 erreurs fréquentes -> 2 mini-exercices avec solutions -> À retenir -> `<Vocabulaire>`.
- **Nouveaux termes proposés pour `docs/glossaire.md`** : `log` (catégorie A).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La commande `tr` (pour *translate*) lit uniquement l'entrée standard (**stdin**) » | f1 |
| « Elle écrit son résultat sur la sortie standard (**stdout**) » | f1 |
| « Son fonctionnement repose sur une table entre deux chaînes de caractères : `tr CHAINE1 CHAINE2` » | f1 |
| « Si oui, il le remplace par le caractère placé au même rang dans `CHAINE2` » | f1 |
| « Pour éviter d'écrire tout l'alphabet, utilise une plage ordonnée comme `'a-z'` ou `'A-Z'` » | f4 |
| « Tu peux aussi utiliser des classes par paires, comme `tr '[:lower:]' '[:upper:]'` » | f5 |
| « Si `CHAINE2` est plus courte que `CHAINE1`, `tr` répète son dernier caractère pour combler l'écart » | f7 |
| « À l'inverse, si `CHAINE2` est plus longue que `CHAINE1`, les caractères en trop sont ignorés » | f1 |
| « L'option `-d` (*delete*) supprime les caractères listés dans `CHAINE1`, sans remplacement » | f2 |
| « L'option `-s` (*squeeze-repeats*) compresse chaque suite de caractères identiques et consécutifs en un seul caractère » | f3 |
| « Si tu combines `-s` avec une traduction ou une suppression, la compression s'exécute après » | f6 |
| « L'option `-c` (*complement*) inverse `CHAINE1` pour viser tous les caractères absents de la liste » | f9 |
| « `tr` ne gère pleinement que les encodages à un octet par caractère » | f8 |
| « Pire, une suppression ciblée peut découper un caractère multi-octet » | f8 |
| « La commande `head` affiche par défaut les 10 premières lignes d'un fichier sur `stdout` » | f10 |
| « À l'inverse, `tail` affiche par défaut les 10 dernières lignes » | f13 |
| « Si tu passes plusieurs fichiers, un **en-tête** indique le nom de chaque fichier » | f10, f13 |
| « Sans fichier (ou avec `-`), elles lisent `stdin` » | f11, f14 |
| « L'option `-n` fixe exactement le nombre de lignes à afficher » | f12, f15 |
| « Avec un signe moins (`head -n -2`), `head` affiche tout sauf les 2 dernières lignes » | f12 |
| « Avec un signe plus (`tail -n +2`), `tail` commence à la ligne 2 » | f15 |
| « Il utilise alors l'option `-f` (*follow*) » | f16 |
| « Ensuite, elle reste active et affiche chaque nouvelle ligne écrite à la fin du fichier » | f16 |
| « Même si le fichier est renommé, `tail` continue à le lire » | f17 |
| « Utilise alors `--follow=name` ou `-F` pour suivre le nom du fichier » | f17 |
