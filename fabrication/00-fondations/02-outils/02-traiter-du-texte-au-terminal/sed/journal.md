# Journal de production — `0.2/sed`

## Plan

- **Décisions** : centrer la leçon sur les usages quotidiens de `sed` dans le fil rouge de la coopérative de karité de Kara (Koffi et Aïcha à Lomé) : substitution `s///`, flags `g` et `i` (et `I`), changement de délimiteur (`s|...|...|g`) pour les URLs et chemins, adresses simples (numéro de ligne, `/motif/`, plage `1,5` et `$`), suppression `d`, extraction `-n '1,5p'`, et précaution absolue avec `-i` (tester sur `stdout` d'abord, sauvegarde `.bak`, différence GNU/WSL vs macOS/BSD `-i ''`).
- **Écarté** : les commandes avancées multi-lignes (`N`, `D`, `h`, `g`, `x`, branchements `b`/`t`) et les expressions régulières complexes qui relèvent d'un usage avancé.
- **Doutes** : aucun ; toutes les commandes `bash` ont été exécutées avec GNU sed 4.9 local le 23 décembre 2026 pour relever les sorties exactes.

## Rédaction

- **Décisions** : structure progressive autour du fil rouge de Koffi et Aïcha (coopérative de karité de Kara). Schéma SVG `sed-schema.svg` montrant le cycle complet ligne par ligne (entrée → pattern space → adresse → commande → stdout par défaut vs `-i` sur place). Trois exemples croissants : (1) `s///` vs `s///gi`, (2) `s|...|...|g`, `/BROUILLON/d`, `4d`, `-n '1,3p'`, (3) `-i.bak` avec sauvegarde. Deux erreurs fréquentes : `/` non échappé dans une URL et syntaxe `-i ''` sur macOS.
- **Écarté** : commandes multi-lignes (`N`, `D`, hold space), groupes de capture `\1` et scripts `-f`.
- **Doutes** : aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « `sed` est un **stream editor** (en français : éditeur de flux) » | f1 |
| « Il lit du texte depuis un fichier ou depuis l'entrée standard (**stdin**) » | f1, f5 |
| « Il applique des transformations simples sur ce flux, puis envoie le résultat sur la sortie standard (**stdout**) » | f1, f16 |
| « Contrairement à un éditeur classique qui charge tout un fichier, `sed` lit l'entrée ligne par ligne en une seule passe » | f2 |
| « Cette méthode le rend rapide, même sur de gros fichiers » | f2 |
| « 1. Il copie la ligne courante dans une mémoire temporaire appelée **pattern space** » | f3, f6 |
| « 2. Il vérifie si la ligne correspond à l'**adresse** demandée » | f8 |
| « 3. Si oui, il exécute la commande demandée sur le **pattern space** » | f6, f7 |
| « 4. Par défaut, il affiche le contenu final du **pattern space** sur `stdout` » | f16 |
| « Important : sans option particulière, `sed` ne modifie jamais le fichier sur ton disque » | f16 |
| « La commande la plus courante de `sed` est la substitution `s` » | f12 |
| « Sans option `-e` ni `-f`, le premier argument qui n'est pas une option est le script `sed` » | f5 |
| « Pour corriger toutes les occurrences sur chaque ligne, ajoute le **flag** `g` » | f14 |
| « En GNU `sed` (Linux et WSL), le flag `I` rend le motif insensible à la casse » | f15 |
| « Sur macOS (et dans `s///` sous GNU `sed`), les flags `i` et `I` jouent ce rôle » | f18 |
| « Dans `s/ancien/nouveau/`, le caractère `/` sert de **délimiteur** » | f12 |
| « la norme permet d'utiliser presque n'importe quel caractère juste après `s` comme délimiteur, sauf le backslash `\` et le retour à la ligne » | f12 |
| « le caractère `&` dans le texte de remplacement représente tout le texte qui a correspondu au motif » | f13 |
| « Par défaut, une commande `sed` s'applique à toutes les lignes du flux » | f8 |
| « Tu peux la restreindre en plaçant une **adresse** juste avant la commande » | f8 |
| « Un numéro de ligne : `4d` applique la commande `d` (*delete*) à la ligne 4 uniquement » | f6, f8 |
| « La commande `d` vide le **pattern space** et passe aussitôt à la ligne suivante » | f6 |
| « Un motif entre slashs : `/BROUILLON/d` supprime toutes les lignes qui contiennent `BROUILLON` » | f10 |
| « Une plage de lignes : `1,5` désigne toutes les lignes de la 1 à la 5 incluse » | f8, f9 |
| « L'adresse `$` désigne la dernière ligne du flux » | f11 |
| « combine l'option `-n` et la commande `p` (*print*) » | f3, f7, f16 |
| « L'option `-n` coupe l'affichage automatique de fin de cycle » | f3 |
| « La commande `p` demande d'afficher explicitement le **pattern space** » | f7 |
| « Pour enregistrer les modifications directement dans le fichier, utilise l'option `-i` » | f4 |
| « En GNU `sed` (Ubuntu, WSL, Git Bash), `-i.bak` modifie le fichier et crée une copie de secours `.bak` » | f4 |
| « Sur macOS (`BSD sed`), `-i` exige toujours un argument d'extension » | f17 |
