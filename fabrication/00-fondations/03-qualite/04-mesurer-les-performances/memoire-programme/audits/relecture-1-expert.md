# Relecture expert — leçon 4.3 `memoire-programme` (27 décembre 2026)

Fichier : `fabrication/00-fondations/03-qualite/04-mesurer-les-performances/memoire-programme/lecon.mdx`

**Verdict : aucun bloquant, 4 importants, 7 mineurs.** Les mesures sont bonnes. Il y a une erreur de raisonnement (mini-exercice 1), une sortie qui diffère dans un vrai terminal, et une limite de WSL notée au journal mais absente de la leçon. Ces remplacements ajoutent peu de prose : la leçon devrait rester sous 1 900 mots, à remesurer.

## Bloquant

Aucun.

## Important

**I1 — ligne 314 — la conclusion du mini-exercice 1 est à l'envers.**
- Texte : « Un seul relevé n'aurait pas suffi pour B et C. »
- Preuve, avec 1 Go libre et le seul pic d'un jour :
  - B passe dans tous les cas : 0,2 Mo s'il est stable, 0,2 × 365 = 73 Mo s'il grandit.
  - C passe aussi dans tous les cas : 1 Mo ou 365 Mo.
  - Seul A change de verdict : 6 Mo s'il est stable, 2 190 Mo s'il grandit.
- Remplacement :
```
Un seul relevé n'aurait pas suffi pour A. Avec 6 Mo pour un jour, il passe si son pic reste stable, mais pas si son pic grandit. C'est la comparaison des deux tailles qui permet de prévoir.
```

**I2 — lignes 61 à 68 — la sortie de `sizes.py` n'est pas celle du terminal de l'apprenante.**
- Texte : « identique avec Python 3.12 et 3.14 », puis `pic 555 Ko` deux fois.
- Preuve : le relevé vient d'une sortie redirigée. Dans un vrai terminal (pty, 3 lancements identiques par version) :
  - 3.12 : `avec la liste : 555 Ko, pic 556 Ko`, puis `sans la liste : 0 Ko, pic 556 Ko`.
  - 3.14 : `pic 555 Ko`, puis `pic 556 Ko`.
  - Cause : le pic vaut environ 555,5 Ko, juste à la limite de l'arrondi. Les appels à `print` et à `show` réservent aussi un peu de mémoire.
- Avec la version 3.14, le pic semble même monter après `del`, ce qui surprendrait une débutante.
- Remplacement de la ligne 61 et du bloc :
````
Lance `python sizes.py`. Sortie relevée le 27 décembre 2026, dans un terminal, avec Python 3.12 :

```text
getsizeof : 85 Ko
avec la liste : 555 Ko, pic 556 Ko
sans la liste : 0 Ko, pic 556 Ko
après reset_peak : 0 Ko, pic 0 Ko
```

Un écart de 1 Ko est normal : `print` réserve aussi un peu de mémoire.
````
- La ligne 70 reste juste. Les autres programmes de la leçon donnent la même sortie dans un terminal et en redirection.

**I3 — lignes 214 et 267 — la limite de mémoire de WSL est cachée au journal (défaut 4 de `redaction.md`).**
- Texte : « Le PC n'a que 8 Go : ça ne tient pas » et « Garde donc une marge entre ton estimation et la RAM libre ».
- Le journal dit : « WSL ne donne pas forcément toute la RAM du PC à Ubuntu : la leçon n'en parle pas, faute de page lue ».
- Preuve : la page « Advanced settings configuration in WSL » (https://learn.microsoft.com/en-us/windows/wsl/wsl-config, consultée le 27 décembre 2026) donne pour `memory` la valeur par défaut « 50% of total memory on Windows ».
- Conséquence : sur un PC de 8 Go, Ubuntu dispose d'environ 4 Go par défaut. Un programme estimé à 5 Go semblerait passer, à tort. La leçon ne dit pas non plus comment lire la RAM libre.
- Remplacement de la dernière phrase de la ligne 267 :
````
Garde donc une marge entre ton estimation et la RAM libre.

Sous Windows, compte avec la RAM d'Ubuntu, pas avec celle du PC. Par défaut, WSL ne lui donne que la moitié de la RAM[^wsl-config]. Un PC de 8 Go laisse donc environ 4 Go à tes programmes. Pour voir la RAM encore disponible, lis la colonne `available` :

```bash
free -h
```
````
- Note à ajouter en bas :
```
[^wsl-config]: Microsoft, [« Advanced settings configuration in WSL »](https://learn.microsoft.com/en-us/windows/wsl/wsl-config) (anglais), consultée le 27 décembre 2026.
```
- À faire avant : lire la page avec `lire_page.py`, puis ajouter la source et le fait à `sources.yaml`. `free -h` n'apparaît dans aucun cours de l'étape 0, et je ne l'ai pas exécuté (machine macOS). Relève-le ou source-le, sinon retire la dernière phrase et le bloc.

**I4 — ligne 259 — correction annoncée sans le code.**
- Texte : « Change-la d'abord : remplace-la par une boucle sur `file`. »
- Preuve : les lignes 9 et 10 du programme utilisent `lines[1:]`. Si l'on remplace seulement la ligne 8, `lines` n'existe plus. Si l'on met `file` dans les deux compréhensions, la seconde lit un fichier déjà épuisé. Il faut fusionner les trois lignes.
- Remplacement de la dernière phrase :
````
Une seule boucle sur `file` remplace les lignes 7 à 10 :

{/* ne pas exécuter : extrait de find_line.py */}
```python
amounts = []
clients = set()
with open("five_days.csv", encoding="utf-8") as file:
    next(file)  # saute l'en-tête
    for line in file:
        parts = line.split(",")
        amounts.append(int(parts[2]))
        clients.add(parts[1])
```

Le résultat ne change pas, et les 3,58 Mo disparaissent.
````
- Essayé en 3.12 et 3.14 : `3667 clients, 12449175000 FCFA`. Les trois plus grosses lignes font 1,84, 0,17 et 0,13 Mo.

## Mineur

**M1 — ligne 216 — « Chaque texte en prend 47 ou 48. »**
- Seule la première ligne du fichier a été mesurée. Sur les 10 000 lignes, l'identifiant fait 48 octets, le client 47, et le montant 44 à 47. Le dictionnaire fait bien 184 partout.
- L'explication s'arrête aussi avant le total, qui répond pourtant à la question posée.
- Remplacement :
```
Chaque texte en prend entre 44 et 48. Au total, une ligne occupe plus de 320 octets en mémoire, soit environ quatorze fois plus que sur le disque.
```

**M2 — ligne 269 — `/usr/bin/time -v` est inutilisable telle quelle.**
- La leçon ne dit ni quoi écrire après, ni quelle ligne lire. La page `time(1)` précise « in Kbytes », ce qui manque.
- Remplacement :
````
Sous Linux, la commande `/usr/bin/time` donne aussi le maximum du programme entier, en Ko[^linux-time] :

```bash
/usr/bin/time -v python year_total.py
```

Cherche la ligne qui commence par `Maximum resident set size`. Si la commande est absente de ton Ubuntu, n'installe rien : `tracemalloc` suffit.
````

**M3 — ligne 210 — « le tampon. Elle fait en général 128 Ko… ».**
- « Elle » suit « le tampon », donc l'accord gêne la lecture. Le mot du métier manque, alors que le module 0.2 (chapitre 3) a déjà enseigné « un **buffer** (en français : tampon) ».
- Remplacement :
```
Python lit le fichier par blocs, dans une petite zone de mémoire : le buffer (en français : tampon). Ce buffer fait en général 128 Ko avec Python 3.14[^python-open-314], et souvent 4 ou 8 Ko avec Python 3.12[^python-open-312].
```
- L'entrée `buffer` du glossaire ne parle que d'un éditeur : l'élargir à la lecture d'un fichier.

**M4 — ligne 250 — `stat.traceback[0].lineno` n'est pas expliqué (défaut 12).** À ajouter après « `[:3]` garde les trois premières. » :
```
`stat.traceback[0].lineno` donne le numéro de la ligne, et `stat.size` sa mémoire en octets.
```

**M5 — ligne 214 — l'estimation part de la valeur de Python 3.14.** L'apprenante lit 3,37 Mo avec 3.12, donc 3,37 × 3 650 ≈ 12 300 Mo. À ajouter après « donc plus de 12 Go » :
```
Avec les 3,37 Mo de Python 3.12, elle trouverait environ 12 300 Mo : la conclusion est la même.
```

**M6 — ligne 290 — « son pic atteint 3,49 Mo » sans version ni date.** C'est la valeur de 3.14. En 3.12, j'obtiens 3,36 Mo. Remplacement :
```
**Symptôme :** la fonction contient `yield`, mais son pic atteint 3,49 Mo pour une journée (relevé le 27 décembre 2026, avec Python 3.14). C'est presque autant que `read_all`.
```

**M7 — lignes 24 et 222 — vocabulaire et glossaire.**
- « leurs **adresses** » : le terme est en gras, mais absent du glossaire. Le module 0.1 (chapitre 6) a enseigné « référence ». Remplacement : `Elle contient des **références** vers eux, et chaque texte est rangé ailleurs.`
- « une photo de la mémoire » : donner le mot anglais, visible dans le code. Remplacement : `prend une photo (*snapshot*) de la mémoire gardée à cet instant`.
- « octet » et « pic de mémoire » : les entrées proposées au journal sont correctes, mais pas encore dans `docs/glossaire.md`.

## Confirmé

- **Code** : tous les fichiers ont été extraits de la leçon et rejoués avec 3.12.16 et 3.14.8.
  - Les valeurs de `year_total.py`, `find_line.py` et `client_count.py` (avant et après correction) sont exactes.
  - Les deux `<Erreur>`, les tailles de fichier (227 819 et 1 139 023 octets) et le zéro après `stop()` sont exacts aussi.
- **Écart entre 3.12 et 3.14** : l'explication est prouvée. En 3.14, forcer `buffering=4096` ramène le pic de 174 733 à 47 309 octets. En 3.12, forcer 131 072 le fait monter à 174 177.
- **Coût du suivi** : 4,3 à 4,5 fois en 3.14, et 6,6 à 6,9 en 3.12. « Environ quatre » et « environ sept » tiennent.
- **Calculs** : 830 Mo, 12 800 Mo, 23 octets par ligne, 2 190, 365 et 3 650 Mo.
- **Sources** : les citations de `tracemalloc`, `open` (3.14 et 3.12), `units(7)` et `time(1)` sont dans les pages lues et disent bien ce que la leçon affirme. Le KiB à 1 024 octets est dans `units(7)`. `sources.py` : 0 bloquant, 5 alertes ; celles que j'ai lues sont de fausses alertes sur des relevés datés.
- **Licences** : « inconnue » est exact pour les deux pages man, qui n'en donnent pas. Aucune recopie signalée.
- **Cohérence** : pas de contradiction avec le module 0.1, chapitre 12. Rien n'empiète sur les chapitres 6 et 7.
- **Forme** : `contenu.py` ne relève aucun constat sur la leçon (code non exécuté par cet outil). Aucune phrase de plus de 20 mots dans le texte courant (tableaux et texte alternatif non comptés), aucun code en ligne de plus de 35 caractères.
- **Schéma** : regardé en image, il est juste, lisible et accordé au texte.

## Non vérifié

- Rien n'a été exécuté sous Ubuntu ni WSL : pics exacts, `free -h`, libellé `Maximum resident set size`, et présence de `/usr/bin/time` par défaut (aucune source trouvée).
- Le comportement réel quand la mémoire déborde sous WSL. La leçon raconte « Le PC ralentit, puis ne répond plus » ; Linux pourrait aussi arrêter le programme.
- Les « 16 à 17 Mo » du programme entier : lus dans le relevé, non remesurés.
- La citation de `sys.getsizeof` : contrôlée par `sources.py` seulement, je n'ai pas relu la page.
- L'affichage dans la plateforme, sur téléphone.
- La cohérence avec les leçons 4.1 et 4.4, dont le `lecon.mdx` n'existe pas encore.

Aucun fichier du dépôt modifié. Essais dans `/private/tmp/claude-501/s/905996829603/scratchpad/expert-4-3/`.
