# Journal de production — 0.2 / archives

## Plan

- **Décisions** :
  - Regrouper `curl`, `zip`/`unzip` et `tar` autour d'un même fil logique : récupérer un fichier depuis le web, compresser/décompresser des dossiers, et appliquer les deux réflexes de sécurité (lister une archive avant d'extraire, lire un script téléchargé avant de l'exécuter).
  - Rester strictement sur les options demandées par la fiche et la consigne (`curl -o`, `-O`, `-L`, `-I`, `-s` ; `zip -r`, `unzip -l`, `unzip -d` ; `tar -czf`, `-xzf`, `-tf`, `-C`).
- **Écarté** :
  - `wget` (hors périmètre), les autres formats de compression (`bzip2`, `xz`, `zstd`) mentionnés brièvement sans les détailler.
  - Les options avancées de `curl` (`-X POST`, `-H`, `-d`) qui relèvent des API HTTP plus tard.
- **Doutes** :
  - Sous Git Bash (Windows), `zip` n'est pas installé par défaut (contrairement à `curl`, `tar` et `unzip`). On a donc testé `tar`, `unzip` et `curl` directement sous Git Bash et sourcé `zip -r` depuis la page man Ubuntu officielle.

## Rédaction

- **Décisions** :
  - Fil rouge : Koffi et Aïcha à Lomé mettent en ligne le site de la coopérative de karité de Kara et gèrent leurs téléchargements et sauvegardes en limitant la consommation du forfait mobile.
  - Exemples 1, 2 et 3 exécutés et relevés le 23 décembre 2026 sous Git Bash.
  - Schéma SVG `assets/archives-schema.svg` en 4 étapes : Inspecter (`curl -I`), Télécharger (`curl -L -o / -O`), Lister avant (`unzip -l` / `tar -tf`), Extraire (`-d` / `-xzf ... -C`).
- **Table des affirmations** :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour récupérer un fichier depuis une adresse web… on utilise curl » | f1 |
| « Par défaut, curl https://example.com affiche la réponse brute sur stdout » | f1, f2 |
| « L'option -o nom_fichier (output) écrit les données reçues… » | f2 |
| « L'option -O (remote-name) enregistre le fichier… et l'écrase sans confirmation » | f3 |
| « Beaucoup de liens publics renvoient vers une nouvelle adresse via une redirection HTTP » | f4 |
| « L'option -L (location) lui demande de suivre la redirection… » | f4 |
| « L'option -I (head) ne télécharge pas le corps… demande uniquement l'en-tête HTTP » | f5 |
| « L'option -s (silent) coupe la barre de progression… continue d'écrire sur stdout » | f6 |
| « On préfère les réunir dans une archive… conservant leurs chemins et leurs dates » | f7, f12 |
| « La compression réduit aussi fortement le poids total, souvent d'un facteur 2 à 3 » | f7 |
| « Pour inclure tout un dossier… ajoute l'option -r (recurse-paths) à zip » | f8 |
| « Pour décompresser, on utilise son compagnon unzip » | f9 |
| « L'outil tar… regroupe d'abord les fichiers en un bloc .tar sans compression » | f12 |
| « On lui ajoute l'option -z (gzip) pour compresser ce bloc… » | f15 |
| « -c crée, -x extrait, -t liste, -z compresse/décompresse, -f indique le nom » | f13, f14, f15 |
| « Par défaut, unzip et tar -xzf extraient tout dans ton dossier courant » | f9, f13 |
| « Utilise unzip -l… ou tar -tf… puis unzip -d ou tar -xzf -C » | f10, f11, f16 |
| « GNU tar retire par défaut le / initial des chemins absolus (sauf avec -P) » | f17 |

