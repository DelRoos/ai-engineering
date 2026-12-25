# Relecture expert — 0.2/sudo-apt

Date : 2026-12-23
Cible : `00-fondations/02-outils/03-le-systeme-linux/sudo-apt/lecon.mdx` et `assets/sudo-apt-schema.svg`

## Contrôles automatiques et métriques

- `python outils/contenu.py --lecon 0.2 sudo-apt ../ai-engineer-fabrication/00-fondations/02-outils/03-le-systeme-linux/sudo-apt/lecon.mdx --executer` : **RÉUSSI** (0 bloquant, 0 alerte).
- `python outils/production/sources.py ../ai-engineer-fabrication/00-fondations/02-outils/03-le-systeme-linux/sudo-apt` : **RÉUSSI** (0 bloquant, 0 alerte).
- Longueur (hors blocs de code, balises MDX, notes de bas de page et `<Vocabulaire>`) : **1 788 mots** (conforme à la cible 1 200–2 000 mots de `docs/guide-pedagogique.md` § 2).
- Licences des sources (`ISC`, `CC-BY-SA-3.0`, `GPL-2.0-or-later`, `MIT`, `CC0-1.0`) : compatibles, aucune copie substantielle détectée.
- Note : `gestionnaire de paquets` est relevé par `tableau-faits.md` comme absent de `docs/glossaire.md`, mais volontairement laissé pour ajout ultérieur.

---

## Constats par gravité

### Bloquant

Aucun bloquant détecté (aucune commande dangereuse non signalée ni erreur factuelle critique mettant l'apprenant en danger).

### Majeur

- [majeur] `lecon.mdx:31` — Affirmation dépassant la citation source (`f19` / `man-apt`) : « Elle ne touche jamais non plus aux fichiers de ton dossier personnel[^man-apt]. » — Preuve : dans `sources.yaml` (`f19`), la citation exacte de `man-apt` indique uniquement `"Removing a package removes all packaged data, but leaves usually small (modified) user configuration files behind, in case the remove was an accident."` ; elle parle des fichiers de configuration du paquet (sous `/etc`), pas du dossier personnel (`/home`). L'ajout dans `sources.yaml` (`f19`, champ `affirmation`) n'est pas présent dans la citation. — Correction attendue : supprimer cette phrase ou la reformuler pour rester strictement fidèle à `f19` (conservation des fichiers de configuration modifiés), ou l'appuyer sur une source dédiée.

- [majeur] `lecon.mdx:74-84` — Sortie de commande inexacte et mal sourcée dans l'Exemple 1 — Preuve : (1) La ligne 74 attribue la sortie à `[^ubuntu-pkg][^man-apt]`, alors qu'aucune de ces deux sources ne contient les métadonnées du paquet `jq`. (2) La ligne 81 affiche `Download-Size: 64,2 kB` avec une virgule alors que la sortie est en anglais (`Description: ...`), où `apt show` utilise un point (`64.0 kB` / `64.2 kB`), et la ligne 82 indique `Installed-Size: 156 kB` alors que sur Ubuntu 24.04 (`noble`, `amd64`), `jq` `1.7.1-3build1` fait environ `112 kB`–`113 kB` installés (vérifié par recherche web le 23/12/2026). (3) De plus, `apt show jq` n'affiche que la taille de `jq` seul (~64 kB), alors que `sudo apt install jq` télécharge aussi ses dépendances (`libjq1`, `libonig5`, soit ~378 kB au total) — nuance essentielle pour le forfait mobile. (4) Enfin, la commande `apt search jq` (ligne 70) n'apparaît pas dans le bloc de sortie. — Correction attendue : relever ou sourcer (ex. `packages.ubuntu.com`) les valeurs exactes pour Ubuntu 24.04 `amd64`, utiliser le point décimal si la sortie est en anglais, et préciser que `apt show` montre la taille du paquet seul tandis que `apt install` annoncera le total avec les dépendances.

- [majeur] `lecon.mdx:94-107` — Sortie de commande mal sourcée et comportement de confirmation imprécis dans l'Exemple 2 — Preuve : la ligne 100 attribue la sortie (`After this operation, 125 kB of additional disk space will be used. / Do you want to continue? [Y/n] Y`) à `[^ubuntu-pkg][^man-apt]`, qui ne mentionnent pas la taille du paquet `tree`. Par ailleurs, sous `apt`, l'installation d'un seul paquet sans dépendances supplémentaires à installer ne déclenche pas systématiquement l'invite `[Y/n]` (contrairement à un paquet avec dépendances). Enfin, les sorties de `sudo apt remove tree` et `sudo apt autoremove` sont absentes du bloc. — Correction attendue : utiliser un exemple dont l'installation tire des dépendances (ou vérifier sur Ubuntu 24.04 réel la sortie exacte de `sudo apt install tree`), et ne pas attribuer des tailles chiffrées de paquets à `man-apt`/`ubuntu-pkg`.

- [majeur] `lecon.mdx:29` et `lecon.mdx:13` — Faits comportementaux sans source — Preuve : à la ligne 29, la description détaillée du résumé affiché par `apt install` et de la demande de confirmation systématique avant téléchargement ne porte aucun renvoi `[^...]`. À la ligne 13, la phrase « Par sécurité, rien ne s'affiche à l'écran pendant que tu tapes, même pas d'étoiles. » est également sans renvoi. — Correction attendue : ajouter les renvois aux sources correspondantes (et préciser à la ligne 29 que la confirmation apparaît lorsqu'il y a des dépendances ou opérations supplémentaires à valider).

- [majeur] `lecon.mdx:215` — Terme de `<Vocabulaire>` absent de `docs/glossaire.md` — Preuve : `purge` figure dans `<Vocabulaire>` (`lecon.mdx:215`) et dans `plan.yaml:55` (`termes_nouveaux`), mais est absent de `docs/glossaire.md` (il n'a pas été signalé par `tableau-faits.md` car il est écrit en code inline `` `--purge` `` à la ligne 31 et non en gras). — Correction attendue : ajouter `purge` à `docs/glossaire.md` (ou le retirer de `<Vocabulaire>` si l'on considère `--purge` comme une simple option de commande).

### Mineur

- [mineur] `lecon.mdx:9` — Renvoi source imprécis : « Seul le **superutilisateur** (*superuser*, *root*) possède les droits complets sur l'ensemble du système[^man-sudo]. » — Preuve : le fait `f1` de `man-sudo` indique que `sudo` permet d'exécuter une commande en tant que superutilisateur ou autre utilisateur, sans définir explicitement les droits complets de `root`. — Correction attendue : reformuler légèrement ou compléter avec `ubuntu-users` si souhaité.

- [mineur] `lecon.mdx:104` — Clarté pour débutant (persona Awa) sur l'invite `[Y/n]` — Preuve : la leçon indique à la ligne 29 « réponds non pour annuler », mais l'invite affichée à la ligne 104 est en anglais (`Do you want to continue? [Y/n] Y`). — Correction attendue : préciser en une phrase que `Y` (*Yes*) confirme et `n` (*No*) annule (et que `Entrée` choisit la majuscule par défaut).

- [mineur] `assets/sudo-apt-schema.svg:37` — Marge horizontale étroite dans le bloc 4 — Preuve : le texte `sudo apt install` (16 caractères en `monospace` à `font-size="21"`, soit ~201 px) tient dans un rectangle de `width="215"`, ce qui laisse environ 7 px de marge de chaque côté selon la police monospace rendue par le navigateur. À 360 px de large, la taille du texte reste conforme (`21 * 360 / 520 ≈ 14.5 px` ≥ 14 px). — Correction attendue : réduire légèrement `font-size` à `20` ou élargir légèrement les boîtes (ex. `220` px) pour éviter tout risque de débordement visuel.

---

## Faits non vérifiés en exécution locale

Les commandes Ubuntu (`sudo apt update`, `apt search jq`, `apt show jq`, `sudo apt install tree`, `sudo apt remove tree`, `sudo apt autoremove`) n'ont pas pu être exécutées directement dans un shell Ubuntu WSL depuis cet environnement Windows ; les vérifications de version et taille de `jq` (`1.7.1-3build1` sur Ubuntu 24.04 `noble`) s'appuient sur une recherche web effectuée le 23 décembre 2026.
