# Journal de production — `0.1/ecrire-fichier`

## Plan

- **Décisions** :
  - Couvrir les trois modes d'écriture texte (`"w"`, `"a"`, `"x"`), `f.write()` (retour du nombre de caractères écrits, conversion obligatoire en `str`, `\n` explicite), `f.writelines()` (sans séparateur ajouté) et `print(..., file=f)`.
  - Fil rouge : Ibrahima qui enregistre les bilans de ventes de Fatou au marché de Sandaga (Dakar) pour ne plus perdre les résultats à la fermeture du terminal.
  - Analogie du cahier de comptes papier (arracher les pages pour `"w"`, tourner à la dernière page pour `"a"`, cahier neuf emballé pour `"x"`).
- **Écarté** :
  - Les modes binaires (`"wb"`, `"ab"`) et les modes mixtes (`"r+"`, `"w+"`, `"a+"`) pour garder la leçon centrée sur un seul sujet.
  - Le bloc `try / except FileExistsError`, car la gestion des exceptions n'est enseignée qu'au chapitre 14.
- **Doutes** :
  - Aucun : tous les comportements et exceptions sont vérifiés dans la documentation officielle Python (`tutorial/inputoutput.html`, `library/functions.html`, `library/io.html`, `library/exceptions.html`).

## Rédaction

- **Décisions** :
  - Trois exemples exécutables progressifs : `"w"` puis `"a"` avec vérification du retour de `write()`, `writelines()` + `print(..., file=f)` sur des montants en FCFA, et démonstration de `FileExistsError` avec le mode `"x"`.
  - Deux encadrés `<Erreur>` sur les pièges les plus courants (`TypeError` sur un entier passé à `write()`, oubli du `\n`).
  - Schéma SVG sobre (`360 × 310`, cartes opaques `#f8fafc` avec bon contraste clair/sombre, texte >= 14 px, flèches avant/après pour `"w"`, `"a"` et `"x"`).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Par défaut, open() ouvre un fichier en lecture seule ("r"), ce qui déclenche une erreur OSError si tu tentes d'y écrire » | f14, f15 |
| « Il existe trois modes principaux pour écrire dans un fichier texte : "w", "a" et "x" » | f16 |
| « Le mode "w" (write, écrire) ouvre le fichier en écriture seule » | f1 |
| « S'il n'existe pas encore, Python le crée automatiquement sur le disque » | f5 |
| « En revanche, si un fichier du même nom existe déjà, Python efface d'abord tout son contenu avant d'écrire » | f1 |
| « Cette remise à zéro se produit dès l'ouverture du fichier, avant même le premier appel à write() » | f17 |
| « Le mode "a" (append, ajouter) crée aussi le fichier s'il n'existe pas encore » | f5 |
| « Mais s'il existe déjà, Python conserve tout le texte présent et place chaque nouvelle écriture tout à la fin » | f2 |
| « Le mode "x" (exclusive creation, création exclusive) sert à créer un fichier neuf en toute sécurité » | f3 |
| « Si le fichier n'existe pas, Python le crée et l'ouvre en écriture, comme avec "w" » | f18 |
| « Il lève alors une exception FileExistsError (erreur de fichier déjà existant) » | f4, f12 |
| « À la sortie du bloc with, Python vide ce tampon et ferme proprement le fichier, même en cas d'erreur » | f13 |
| « Sans bloc with ni fermeture manuelle, les dernières lignes écrites risquent de ne pas être enregistrées sur le disque » | f19 |
| « Elle écrit la chaîne de caractères passée en argument et renvoie le nombre de caractères écrits » | f6 |
| « Si tu veux écrire un nombre ou une liste, convertis-les d'abord en texte avec str() ou une f-string » | f7 |
| « De plus, write() n'ajoute jamais de retour à la ligne automatique » | f6 |
| « En mode texte par défaut, Python traduit automatiquement chaque \n en séparateur de ligne adapté à ton système d'exploitation » | f8 |
| « Comme write(), writelines() n'ajoute aucun séparateur de ligne entre les éléments » | f9 |
| « En contrepartie, print() ne fonctionne qu'avec des fichiers ouverts en mode texte, jamais en mode binaire » | f10, f11 |
| « Cause : en mode texte, write() n'accepte que des chaînes de caractères (str), jamais des nombres entiers ou décimaux » | f7 |
| « Cause : ni f.write() ni f.writelines() n'ajoutent de saut de ligne \n à la fin du texte écrit » | f6, f9 |
