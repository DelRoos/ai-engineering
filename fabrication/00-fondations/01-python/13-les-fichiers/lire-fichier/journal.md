# Journal de production — `0.1/lire-fichier`

## Plan

- **Décisions** :
  - Centrer la leçon sur la lecture d'un fichier texte avec `open()`, le mode `"r"` par défaut, `.read()`, `.read(size)`, `.readline()`, `.readlines()` / `list(file)`, le parcours ligne par ligne avec `for line in file:`, et la fermeture explicite avec `.close()`.
  - Annoncer `with` pour la leçon suivante et `encoding="utf-8"` pour celle d'après, conformément à la progression du chapitre 13.
  - Fil rouge : Kodjo à Lomé qui enregistre les commandes de sa quincaillerie dans `ventes.txt` et calcule son total du jour.
  - Analogie du robinet relié à une citerne d'eau (vanne ouverte avec `open()`, seau avec `.read()`, verres un par un avec `for`, vanne fermée avec `.close()`).
- **Écarté** :
  - L'écriture de fichiers (`"w"`, `"a"`, `.write()`), traitée dans la leçon `ecrire-fichier`.
  - Le gestionnaire de contexte `with`, traité dans la leçon `with`.
  - L'argument `encoding="utf-8"`, traité dans la leçon `encodage`.
- **Doutes** :
  - Aucun : tous les comportements de `open()`, `read()`, `readline()`, `readlines()`, `close()`, `closed`, `FileNotFoundError` et `ValueError` sont sourcés dans la documentation officielle Python 3.

## Rédaction

- **Décisions** :
  - Trois exemples progressifs : lecture complète de `ventes.txt` (marquée `{/* ne pas exécuter */}` car le fichier n'est pas présent dans l'environnement de test), parcours ligne par ligne avec calcul du total en FCFA (idem), et démonstration exécutable de `FileNotFoundError` sur un fichier absent.
  - Deux encadrés `<Erreur>` : `ValueError: I/O operation on closed file.` et le double saut de ligne avec `print(line)`.
  - Schéma SVG (`360 × 360`, 4 étapes visuelles, texte >= 14 px, lisible sur fond clair et sombre).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Tu demandes l'ouverture de ce canal avec la fonction intégrée `open()` » | f1 |
| « Cette fonction prend en général deux arguments : le path (chemin) du fichier et le mode d'ouverture » | f1, f2 |
| « Le premier argument indique où se trouve le fichier sur ton ordinateur » | f7 |
| « Tu peux donner un path relatif, calculé depuis ton dossier de travail actuel » | f7 |
| « Tu peux aussi donner un path absolu depuis la racine du disque » | f7 |
| « Le second argument indique ce que tu comptes faire du fichier » | f2 |
| « Pour lire sans rien modifier, tu passes la chaîne `"r"`, initiale de read » | f2 |
| « Ce mode `"r"` est d'ailleurs optionnel : si tu l'omets, Python l'utilise par défaut » | f3 |
| « Par défaut, `open()` ouvre aussi le fichier en mode texte, ce qui correspond au mode `"rt"` » | f4 |
| « En mode texte, Python lit des chaînes de caractères (`str`) et non des octets bruts » | f5 |
| « Sous Windows, une fin de ligne s'écrit souvent `\\r\\n`, alors que Linux utilise `\\n` » | f6 |
| « En mode texte, Python convertit automatiquement ces fins de ligne en un simple `\\n` lors de la lecture » | f6 |
| « Quand l'ouverture réussit, `open()` renvoie un objet fichier » | f1 |
| « Si le fichier n'existe pas à l'adresse donnée, Python lève l'exception FileNotFoundError » | f8, f9 |
| « Plus largement, tout problème d'accès au disque lève une `OSError` » | f8 |
| « La plus directe est `.read()` » | f10 |
| « Sans argument, `file.read()` lit tout le fichier d'un seul coup et renvoie une seule chaîne `str` » | f10 |
| « Si le fichier pèse plus lourd que ta RAM, ton programme risque de saturer la mémoire » | f10 |
| « Sur un PC portable de 4 Go ou 8 Go de RAM, c'est un vrai danger » | règle de la formation |
| « Tu peux alors passer un nombre entier en argument, comme `file.read(100)` » | f10 |
| « Python lit alors au maximum 100 caractères, ce qui limite la mémoire utilisée » | f10 |
| « La méthode renvoie alors une chaîne vide `""` » | f11 |
| « La méthode `file.readline()` lit exactement une ligne depuis la position du curseur » | f12 |
| « Elle garde le caractère de saut de ligne `\\n` à la fin de la chaîne renvoyée » | f12 |
| « Seule la toute dernière ligne du fichier n'a pas de `\\n` si le fichier se termine sans retour à la ligne » | f12 |
| « Une ligne vide au milieu du fichier contient quand même son retour à la ligne : `readline()` renvoie `"\\n"` » | f13 |
| « En revanche, quand le curseur atteint la fin du fichier, `readline()` renvoie la chaîne vide `""` » | f13 |
| « Tu peux parcourir l'objet fichier directement avec une boucle `for` » | f14 |
| « Python lit alors une seule ligne à la fois en mémoire, vite et proprement » | f14 |
| « Tu peux appeler `file.readlines()` ou passer l'objet fichier à `list(file)` » | f15 |
| « Tu appelles pour cela la méthode `file.close()` » | f16 |
| « Cette instruction ferme le canal et libère aussitôt les ressources du système d'exploitation » | f16 |
| « Une fois `file.close()` exécuté, l'objet fichier devient inutilisable » | f20 |
| « L'attribut `file.closed` passe alors à `True` » | f19 |
| « Si tu essaies encore de lire dessus, Python lève une exception `ValueError` » | f17 |
| « En revanche, appeler `file.close()` une deuxième fois ne provoque pas d'erreur et reste sans effet » | f18 |
| « Il permet de fermer le fichier automatiquement, même si une erreur survient pendant la lecture » | f21 |
