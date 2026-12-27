# Journal de fabrication — `0.3/logging`

## Recherche — 27 décembre 2026

### Décisions
- Deux recherches (français, anglais). Pages lues : Python 3.14 « Logging guide » et `logging` (référence), pytest 9.0.x « How to manage logging », OWASP « Logging Cheat Sheet » (CC BY-SA 4.0, lue ce jour pour la partie sur les données à exclure).
- Le module 0.1 ne parle pas de logging (chapitre 18 : seulement `sys.stderr`). Le module 0.2 emploie le mot « log » (cron) et enseigne `*.log` dans `.gitignore` : la leçon renvoie, sans réexpliquer.

### Écarté
- « Logging cookbook » : page gardée en cache, mais non citée. Billets de blog vus dans les résultats : non lus.
- Page française de la doc de Python : non lue, la page 3.14 en anglais fait référence.

### Doutes
- aucun.

## Extraction — 27 décembre 2026

### Décisions
- 21 faits, citations recopiées du texte gardé dans `fabrication/pages/`. Certaines s'arrêtent à la fin d'une ligne de la page.

### Écarté
- `handlers`, `Formatter`, `dictConfig`, `force=True`, `isEnabledFor`.

### Doutes
- aucun.

## Plan — 27 décembre 2026

### Décisions
- Les niveaux et le seuil d'abord, à l'écran ; le fichier ensuite ; les données sensibles en dernier.
- Raison donnée pour `%s` : l'assemblage retardé du texte (doc de Python). La leçon dit que l'effet est invisible sur un petit programme.

### Écarté
- Sorties multiples et rotation : une phrase. `caplog` : une phrase.

### Doutes
- aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Un script extrait les fichiers du texte de la leçon et rejoue les gestes dans l'ordre, dans un dossier neuf.
- Dans `audits/releves/` et dans la leçon, le dossier temporaire est remplacé par `/home/awa/frais-logging`, et le chemin de la bibliothèque par `…/lib`.
- Transferts désignés par un identifiant (`T-103`), jamais par un nom : l'exemple suit la règle de la leçon.
- Numéros `000000034` et `000000078`, code `0000` : inventés, et visiblement faux.
- Version à 1 528 mots, puis deux ajouts : pourquoi régler une seule fois, et le nom d'un autre module dans le fichier.
- « 7 mille » plutôt qu'une lettre O à la place d'un zéro, invisible à l'écran.
- `logger.exception` écrit la valeur reçue dans le traceback : la leçon le dit, car un code PIN mal saisi partirait en clair (relevé 14).
- cron : chemin complet pour `filename`, et redirection gardée pour les erreurs non attrapées (relevés 09 et 10).
- Mini-exercice 2 : traceback coupé par `…`, car les repères `^` changent avec la version de Python.

### Écarté
- Installer une tâche cron pour de vrai : déjà vu au module 0.2.

### Doutes
- Rien n'a été relevé sous Ubuntu, ni avec Python 3.11 ou 3.12. La ligne de repères `^` annoncée pour ces versions vient des règles communes : non relevée, écrite avec « peut ».
- cron n'a pas été lancé : seul le lancement depuis un autre dossier a été joué.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « N'appelle aucun fichier `logging.py`… » | relevé 15 |
| « Il y en a cinq, du moins grave au plus grave », tableau | f1, f2, f3, f4 |
| Exemple 1 : trois messages, puis cinq | relevés 01 et 02 |
| « Un message moins grave que le seuil n'est pas produit » | f6 |
| « Par défaut, le seuil est `WARNING` » | f5 |
| « Chaque ligne dit ainsi de quel fichier elle vient » | f7 |
| « On l'appelle une seule fois… avant le premier message » | f8, f15 |
| « Le premier réglage gagne, et les suivants sont ignorés » | f15 (sauf `force=True`, non enseigné) ; relevé 07 |
| « si personne ne l'appelle, tu perds l'heure, le niveau… » | relevé 16 |
| « Ses messages iraient dans le même `night.log`, avec `fees`… » | relevé 17 |
| Exemple 2 : contenu de `night.log` | relevé 03 |
| « Avec Python 3.11 ou 3.12, une ligne de repères… » | règles communes, point 4 ; non relevé |
| « `logger.exception` écrit un message de niveau `ERROR`… » | f12 et f13 ; relevé 03 |
| « par défaut, chaque lancement écrit à la suite » | f9 ; relevé 04 |
| « Avec `logging.WARNING`, il n'y aurait ni début, ni fin » | relevé 05 |
| « Python construit son texte avant… » | relevé 13 |
| « logging attend le dernier moment… » | f10 ; relevé 13 |
| « Un appel de fonction écrit dans les arguments… » | f11 |
| « Un fichier de log se copie, s'envoie… » | raisonnement |
| « En général, dit-elle, un mot de passe… » | f17, f18, f19 |
| « Les noms et les numéros de téléphone peuvent… » | f20 |
| « jamais de code PIN… », « masque-le », « un identifiant » | règle de la formation |
| Exemple 3 | exécuté par `contenu.py` ; relevé 06 |
| « Un traceback peut aussi révéler une donnée » | relevés 03 et 14 |
| « `night.log` est créé dans le dossier d'où part la commande » | relevé 10 |
| « cron part de ton dossier personnel » | module 0.2, chapitre 4 |
| « Une erreur que tu n'attrapes pas… pas dans `night.log` » | relevé 09 |
| « `print` reste le bon choix… » | f14 |
| « plusieurs sorties, ou un nouveau fichier chaque jour » | même page (« Useful Handlers ») |
| « la fixture `caplog` donne accès aux logs » | f21 |
| Erreur 1 : symptôme et cause | relevé 07 ; f15, f16 |
| Erreur 2 : symptôme, « ce message est perdu » | relevé 08 |
| Mini-exercice 2 : avant et après | relevés 11 et 12 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| logging (le) | A | journalisation | Module de la bibliothèque standard de Python qui écrit des messages datés et classés par niveau, à l'écran ou dans un fichier | « lo-guigne » | 0.3 |
| logger (le) | A | enregistreur | Objet qui reçoit les messages de log d'un module et porte son nom | « lo-gueur » | 0.3 |
| niveau de log (le) | B | *log level* | Importance d'un message de log : `DEBUG`, `INFO`, `WARNING`, `ERROR` ou `CRITICAL` | — | 0.3 |

L'entrée « log » existe avec le module 4.7 : elle est expliquée ici (et employée dès le 0.2).

## Corrections — 27 décembre 2026 (relecture expert 1)

### Appliqué
- I1 : code PIN, attraper l'erreur ; sinon le traceback montre la valeur, et le fichier de la redirection cron demande les mêmes précautions (relevé 22).
- I2 : `chmod 600 night.log`. La commande est bien au module 0.2, chapitre 4 (`~/.ssh/config`) ; `chmod` et `ls -l` y sont expliqués au chapitre 3. Fait f22 (OWASP). Relevé 18 : `-rw-r--r--`, puis `-rw-------`, gardé après un autre lancement. La leçon montre seulement l'état final, car l'état de départ n'a pas été relevé sous Ubuntu.
- I3 : exemple de chemin complet (relevé 20) et échec de `~` (relevé 19).
- I4 : énoncé du mini-exercice 2 complété : `mask.py`, place du réglage, traceback attendu.
- I5 : `not enough arguments for format string`, et valeurs en clair à la ligne `Arguments:` (relevés 08 et 21).
- M1, M2, M3, M4, M5, M6, M8 : appliqués. Mini-exercice 2 rejoué (relevé 12, heures mises à jour).
- M7 : deux phrases courtes (fait f23, relevé 23).

### Refusé ou laissé
- M9 : les entrées restent dans « Glossaire proposé », l'intégrateur les pose.

### Doutes
- Rien de nouveau n'a été relevé sous Ubuntu, ni avec Python 3.11 ou 3.12.

### Affirmations ajoutées

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Limite aussi qui peut lire le fichier » | f22 |
| « La ligne commence maintenant par `-rw-------`… », « gardent ce réglage » | relevé 18 |
| « Une valeur saisie peut aussi contenir… » | f23 ; relevé 23 |
| « La fonction suppose un numéro complet… » | déduction du code |
| « Si tu ne l'attrapes pas, son traceback montre aussi la valeur » | relevé 22 |
| « N'écris pas `~`… `FileNotFoundError` » | relevé 19 |
| « S'il y a trop de `%s`… », « à la ligne `Arguments:` » | relevés 21 et 08 |

Relevé ajouté par la session principale : exemple 2 joué avec Python 3.12.16, la ligne de repères `^` apparaît bien ; le reste est identique, heures et chemins mis à part.
