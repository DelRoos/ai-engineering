# Journal — 0.0/fichiers-dossiers (Claude, 30 novembre 2026)

## Recherche et extraction — 2026-11-30

### Décisions
- Pages officielles en français d'abord : Microsoft Support (extensions), Microsoft Learn (nommage, KNOWNFOLDERID), Apple (extensions, dossiers, Aller au dossier), aide GNOME (parcourir, renommer, fichiers cachés), cahier de l'administrateur Debian (/home, ~), docs Python (.py).
- Le Crabe Info (blog-expert) seulement pour l'affichage « C:\Utilisateurs » et le nom du dossier tiré de l'adresse e-mail (Windows 11, compte Microsoft) : aucune page Microsoft trouvée.

### Écarté
- Page Microsoft « Explorateur de fichiers dans Windows » : injoignable (connexion fermée).
- Forums (generation-nt, Microsoft Q&A) sur desktop.ini et le nom localisé « Utilisateurs » : forums, pas des sources.
- Ninjaone, justgeek, clubic : tutoriels redondants avec la page Microsoft.

### Doutes
- Affichage « Utilisateurs » par l'Explorateur d'un Windows 10 en français, pour le dossier `C:\Users` : aucune page officielle ; le PC de rédaction est en anglais (en-US), `C:\Users\desktop.ini` illisible. Laissé en `TODO(vérifier)` dans la leçon.
- Le nom tiré de l'adresse e-mail est affirmé pour Windows 11 ; non vérifié pour Windows 10 : la leçon le limite à Windows 11.

## Plan — 2026-11-30

### Décisions
- Un seul sujet : l'adresse d'un fichier (path) et son vrai nom (extension). Les déplacements (`cd`, `..` en pratique) restent pour `naviguer`.
- `path` en catégorie A, comme la fiche (vocabulaire du module) ; `extension` et `dossier personnel` en B.
- Analogie de l'adresse de livraison à Bamako, avec sa limite (même nom dans deux dossiers).

### Écarté
- Chemins relatifs détaillés : leçon `naviguer`.
- Chemin `/Users/nom` sur Mac : aucune page lue ne l'écrit en toutes lettres ; la leçon dit « dossier Utilisateurs » et `~`.

### Doutes
- aucun autre que ceux de l'extraction.

## Rédaction — 2026-11-30

### Décisions
- Le piège `notes.py.txt` est une déduction (extension cachée + renommage) ; écrit sans renvoi.
- Règle de la formation : noms en minuscules, sans espaces ni accents, avec tirets.
- Retirés faute de source : la confirmation de Windows quand on change une extension ; le tilde au clavier français (`AltGr`+`2`).

### Écarté
- Une section « fichiers cachés sous Windows » : sans source lue ; la leçon ne parle que de GNOME.

### Doutes
- `TODO(vérifier)` sur « Utilisateurs » (voir plus haut).
- « Windows peut aussi la cacher » : déduit de la page Microsoft (« Si vous ne voyez pas les extensions… »), sans renvoi.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour le système, un dossier n'est d'ailleurs qu'un fichier spécial » | f16 |
| « D'abord le nom, puis une extension de trois ou quatre caractères » | f1 |
| « Apple décrit la même chose sur Mac » | f10 |
| « Elle dit à l'ordinateur quelle application a créé le fichier » | f2 |
| « txt : un fichier texte sans mise en forme » ; jpg ; exe | f7, f9, f8 |
| « pdf : un document PDF » | f15 |
| « py : un fichier de code Python » | f35 |
| « Sous macOS, elle l'est habituellement » | f11 |
| « Windows 10 : … Affichage, … Afficher/masquer » | f6, f4 |
| « Windows 11 : … menu Afficher » | f5 |
| « Mac : … Finder, Réglages, Options avancées » | f12, f13 |
| « Linux (bureau GNOME) : … ne sélectionne que la partie avant le dernier point » | f15 |
| « Modifier l'extension ne convertit pas le fichier » | f3 |
| « tu risques de ne plus pouvoir l'ouvrir » | f14 |
| « GNOME ne sélectionne pas l'extension … en principe, on n'y touche pas » | f15 |
| « Windows commence par la lettre du disque … C:\ » | f18 |
| « séparé par une barre oblique inverse » | f17 |
| « Mac et Linux commencent par une barre oblique » | f28 (Mac) ; Linux : exemples `/home/` de f30 |
| « par défaut, C:\Users\ suivi de ton nom d'utilisateur » | f23 |
| « Un guide en français écrit ce dossier C:\Utilisateurs\ » | f24 |
| « Sous Windows 11, avec un compte Microsoft … cinq premiers caractères » | f25 |
| « Mac : c'est le dossier de départ … Utilisateurs » | f26, f27 |
| « le dossier /home/ contient les dossiers personnels » | f30 |
| « le tilde, ~ » ; « Le terminal le remplace par le vrai path » | f29, f31 |
| « la barre de chemin … dossier actuel et tous ses dossiers parents » | f32 |
| « deux points, .., le désignent » | f19 |
| « certains caractères sont interdits » | f21 |
| « ne doit pas non plus finir par une espace ou un point » | f22 |
| « Windows traite NOTES, Notes et notes comme le même nom … Linux peuvent » | f20 |
| « Écris tes noms en minuscules, sans espaces ni accents » | règle de la formation |
| « un nom qui commence par un point est caché » ; « Ctrl+H » | f33, f34 |

## Corrections après la relecture 1 (expert) — 2026-11-30

0 bloquant, 7 majeurs, 14 mineurs (`audits/relecture-1-expert.md`).

- Appliqué (majeurs) : symptôme réel de `notes.py.txt` relevé (Python 3.13, « can't open file … No such file or directory ») ; masquage limité aux types connus, réglage par défaut (MITRE T1036.007, f38) ; scénario de départ refait (`notes.py` et `notes.py.txt`, document texte renommé) ; « étiquette du type » au lieu de « vrai type » ; « souvent trois ou quatre caractères », extension = après le dernier point (f15) ; `C:\Utilisateurs` retiré du code, `Downloads` prouvé par KNOWNFOLDERID en anglais (f39 ; la page française est mal traduite) ; « rien à régler » sous GNOME retiré ; risque `facture.pdf.exe` ajouté (f36-f38).
- Appliqué (mineurs) : renvois sur jpg et exe ; racine Linux prouvée par Debian (f40) ; casse sous Windows reformulée comme consigne de Microsoft ; « deux points collés » ; mini-exercice 1 sur `Documents\factures` ; exemple 1 donne `C:\Users\moussa` ; texte alternatif du schéma ; « Enregistrer sous » retiré ; « Ne t'étonne pas ».
- Non appliqué : fenêtre de confirmation de Windows au changement d'extension (aucune page lue) ; libellé « Préférences » avant macOS 13 (la page Apple citée est celle de la version actuelle) ; `~` dans PowerShell (vu en leçon `naviguer`) ; casse sur Mac (aucune page lue).
- Reste : `TODO(vérifier)` sur les noms traduits de l'Explorateur en français (question au mainteneur) ; alerte `sources.py` sur la date de la sortie relevée (c'est une observation datée, pas un fait de source).
