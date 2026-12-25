# Relecture expert — `securite` (module 0.0, chapitre 5)

Date de relecture : 3 décembre 2026.

## Résumé

La leçon est claire, bien structurée (1 347 mots hors code et notes, phrases courtes, tutoiement respecté, bon ancrage local) et couvre bien les réflexes de base attendus. Elle comporte toutefois **1 défaut bloquant** (durée du cache `sudo` fausse pour Ubuntu et absente de la citation), **5 défauts majeurs** (sources manquantes pour Git et VS Code, verbe affaibli sur la 2FA GitHub, citation `f1` incomplète, schéma SVG illisible sur 360 px et purement textuel, termes absents du glossaire / format B non respecté) et **4 défauts mineurs**.

---

## Bloquants

- [bloquant] `lecon.mdx:25`, `lecon.mdx:27`, `lecon.mdx:138` — **Durée du cache `sudo` inexacte pour Ubuntu et non prouvée par la citation** — La leçon écrit : « Quand tu tapes `sudo`, Ubuntu te demande ton mot de passe […] Par défaut, il garde ensuite cette autorisation en mémoire pendant 5 minutes dans ce terminal[^sudo-man]. » (repris lignes 27 et 138). Or, sous **Ubuntu** (le système explicitement nommé), le délai par défaut (`timestamp_timeout`) est de **15 minutes** (5 minutes est la valeur par défaut du code amont de `sudo`, modifiée par Debian/Ubuntu ; vérifié le 3 décembre 2026). De plus, la citation `f2` dans `sources.yaml` (`"sudoers policy caches credentials on a per-terminal basis"`) ne mentionne aucune durée : la phrase dit plus que la source. — **Correction attendue** : Vérifier le comportement réel sous Ubuntu (`/etc/sudoers` ou `man sudoers` sous Ubuntu), corriger « 5 minutes » en « 15 minutes » (ou préciser « 15 minutes par défaut sous Ubuntu »), et ajouter dans `sources.yaml` une source et une citation qui mentionnent explicitement cette durée.

---

## Majeurs

- [majeur] `lecon.mdx:16-17`, `lecon.mdx:104`, `lecon.mdx:137` — **Faits vérifiables sans source (`git-scm.com` et `code.visualstudio.com`)** — Les adresses officielles `git-scm.com` (pour Git sous Windows) et `code.visualstudio.com` (pour VS Code) ne portent aucun renvoi `[^id]` et ne figurent pas dans `sources.yaml` (seule l'adresse `python.org/downloads` / Microsoft Store est sourcée par `[^python-windows]`). — **Correction attendue** : Lire les pages officielles de téléchargement de Git et de VS Code avec `outils/production/lire_page.py`, les ajouter à `sources.yaml` avec leurs citations exactes, et ajouter les renvois `[^id]` correspondants dans `lecon.mdx`.

- [majeur] `lecon.mdx:52` — **Infidélité à la source sur le verbe (« demande » vs *required*)** — La leçon écrit : « Depuis mars 2023, GitHub **demande** aux contributeurs d'activer la **double authentification (2FA)**[^github-auth]. » La citation `f5` dans `sources.yaml` dit : *« As of March 2023, GitHub **required** all users who contribute code on GitHub.com to enable one or more forms of two-factor authentication (2FA). »* (« impose » / « exige », et non une simple demande facultative ; `sources.yaml` `f5` traduit d'ailleurs par « impose »). — **Correction attendue** : Remplacer « demande aux contributeurs » par « impose aux contributeurs de code sur GitHub.com » (ou « exige des contributeurs »).

- [majeur] `sources.yaml:36-40` et `lecon.mdx:25` — **Citation `f1` insuffisante pour l'affirmation sourcée** — La phrase `lecon.mdx:25` (« La commande **`sudo`** demande au système d'exécuter une commande avec les droits du **superutilisateur** […] ») renvoie à `[^sudo-man]`, mais la citation `f1` dans `sources.yaml` (`"authenticate themselves with a password or another authentication mechanism."`) ne mentionne que l'authentification et ne prouve pas l'exécution avec les droits du superutilisateur. — **Correction attendue** : Compléter `f1` dans `sources.yaml` avec la citation exacte de `sudo.man` qui définit `sudo` (exécution d'une commande en tant que superutilisateur / `root`).

- [majeur] `assets/securite-schema.svg:1-20` et `lecon.mdx:34` — **Schéma non conforme au guide pédagogique (§ 1.7) : texte trop petit sur 360 px et image uniquement textuelle** — Avec `viewBox="0 0 540 420"`, la réduction sur un écran de 360 px (facteur 0,667) ramène les textes de `14 px` à **9,3 px** et les titres de `16 px` à **10,7 px**, sous le seuil obligatoire de `14 px` une fois réduit. De plus, le SVG ne contient aucun flux, flèche ni relation : c'est une liste de 4 encadrés de texte, alors que le § 1.7 interdit les images de texte (« Un schéma montre ce qu'une phrase explique mal : des étapes, un flux, des parties qui s'emboîtent […] Jamais une image de texte ou de code »). — **Correction attendue** : Soit remplacer ce visuel par un véritable schéma de décision/flux (par exemple le parcours d'une commande trouvée en ligne : « Commande trouvée → Source officielle ? → Contient `sudo` ou `|` ? → Lire chaque mot → Exécuter ou refuser ») avec une taille de texte >= 14 px une fois réduit à 360 px (ex. `viewBox="0 0 360 ..."` et `font-size >= 14`, ou `font-size >= 21` dans un `viewBox` de 540 px), soit supprimer le SVG s'il ne fait que répéter la liste des règles.

- [majeur] `lecon.mdx:25`, `lecon.mdx:50`, `lecon.mdx:52` et `docs/glossaire.md` — **Termes techniques absents du glossaire et format de catégorie B incomplet** —
  1. `**gestionnaire de mots de passe**` (ligne 50) et `**double authentification (2FA)**` (ligne 52) sont mis en gras comme termes techniques mais sont absents de `docs/glossaire.md`.
  2. Pour les termes de catégorie B (`guide-pedagogique.md` § 3.1), l'équivalent anglais en italique entre parenthèses manque à la première apparition : `**superutilisateur**` (*superuser*), `**gestionnaire de mots de passe**` (*password manager*), `**double authentification (2FA)**` (*two-factor authentication*, qui explique en plus le sigle `2FA`).
  — **Correction attendue** : Ajouter `gestionnaire de mots de passe` et `double authentification (2FA)` dans `docs/glossaire.md` et mettre la première apparition de chaque terme de catégorie B au format `**terme français** (*english term*)`.

---

## Mineurs

- [mineur] `lecon.mdx:42` et `lecon.mdx:118` — **Jargon non défini (« tube » et symbole `|`)** — La ligne 42 montre `curl ... | bash` et la correction du mini-exercice 1 (ligne 118) parle du « tube `| bash` » sans que le rôle du symbole `|` (*pipe*, tube) ait été expliqué dans cette leçon ni dans les chapitres précédents du module 0.0. — **Correction attendue** : Expliquer en une phrase simple à la ligne 42 ce que fait le symbole `|` (« Le symbole `|`, appelé **tube** (*pipe*), envoie directement le contenu téléchargé vers `bash` pour l'exécuter »).

- [mineur] `lecon.mdx:44` et `lecon.mdx:54` — **Termes techniques avancés non définis pour le module 0.0 (`base64`, `clé d'API`, `token`)** — À la ligne 44, `encodés (\`base64\`)` n'est pas expliqué pour une débutante (dire simplement « transformées en texte illisible, par exemple en `base64` »). À la ligne 54, `clé d'API` est mentionné alors que `API` n'est introduit qu'au module 0.5, et `token` figure dans `docs/glossaire.md` uniquement dans le sens LLM (module 3.1), pas dans le sens « jeton d'accès » (*access token*). — **Correction attendue** : Clarifier brièvement `base64` et `clé d'API` (ex. « mot de passe secret d'un service, appelé clé d'API ») pour Awa.

- [mineur] `lecon.mdx:19` — **Clarté sur `apt` vs `pip` dans `.venv`** — La phrase « Sous Ubuntu (WSL), utilise le gestionnaire de paquets officiel (`apt`) ou `pip` à l'intérieur de ton environnement `.venv`. » met `apt` et `pip` sur le même plan juste avant la Règle 2 sur `sudo`, sans préciser que `apt` s'utilise avec `sudo` (car il vient des dépôts officiels Ubuntu) alors que `pip` dans `.venv` s'utilise sans `sudo`. — **Correction attendue** : Préciser en une demi-phrase : « (`apt` avec `sudo` pour les outils Ubuntu, ou `pip` sans `sudo` dans ton environnement `.venv`) ».

- [mineur] `lecon.mdx:7` et `lecon.mdx:56` — **Cohérence entre l'annonce des « quatre règles » et la « Règle bonus »** — L'introduction (ligne 7) annonce « les quatre règles de sécurité de base », puis une « Règle bonus : garder son système à jour » apparaît ligne 56 sans être reprise dans `#### À retenir` ni dans `plan.yaml`. — **Correction attendue** : Soit intégrer la mise à jour dans l'annonce et `#### À retenir`, soit la présenter dans un encadré `<Astuce>` plutôt que comme une 5e règle.

---

## Termes à ajouter au glossaire (`docs/glossaire.md`)

1. **double authentification (la), 2FA** — Cat. B (*two-factor authentication*, 2FA) — Vérification en deux étapes lors de la connexion : mot de passe plus code temporaire ou clé physique — Prononciation : « tou-èf-é » (pour 2FA) — Module : `0.0` (section *Le PC et son système* ou *Outils du développeur*).
2. **gestionnaire de mots de passe (le)** — Cat. B (*password manager*) — Logiciel ou coffre-fort qui crée et mémorise des mots de passe uniques et aléatoires pour chaque site — Prononciation : — — Module : `0.0`.
3. *(À noter)* **jeton d'accès (le)** / **access token** — Si conservé dans le glossaire dès 0.0, distinguer du *token* de LLM (module 3.1) ou éviter le mot anglais `token` ici en gardant « jeton d'accès ».

---

## Faits non vérifiés

- **Contenu complet des pages sources (`pages/`)** : le dossier `pages/` est absent de `fabrication\00-fondations\00-preparer-son-pc\05-sauvegarder-et-verifier\securite\`. Je n'ai donc pas pu consulter les textes complets archivés de `sudo-man`, `python-windows` et `github-auth` pour vérifier d'éventuelles nuances de contexte autour des citations.
- **URLs officielles de Git (`git-scm.com`) et VS Code (`code.visualstudio.com`)** : non présentes dans `sources.yaml` ni dans `pages/`.
