# Relecture expert : leçon 3.4 `logging`

**Verdict : aucun bloquant, 5 importants, 9 mineurs.** Les faits cités sont fidèles aux sources, à deux nuances près (M1, M8). Les sorties que la leçon affiche se rejouent à l'identique avec Python 3.14, aux heures et aux chemins près. Les défauts importants touchent surtout la sécurité : la leçon pose « jamais de code PIN », mais laisse trois chemins de fuite ouverts.

Fichier relu : `fabrication/00-fondations/03-qualite/03-deboguer/logging/lecon.mdx` (numéros de ligne ci-dessous).
Longueur : 1 604 mots, calculés avec `nb_mots` et `sans_code` de `contenu.py`. Il reste environ 290 mots avant le plafond de 1 900. Aucune phrase de plus de 20 mots.

## Bloquant

Aucun.

## Important

**I1. l. 236 et 246 : le conseil sur le code PIN est incomplet, et la redirection cron rouvre la fuite.**
- La leçon dit d'éviter `logger.exception` pour une donnée secrète. Elle conseille ensuite de garder `>> … 2>&1`, qui enregistre le traceback de toute erreur non attrapée.
- Preuve : essai avec un `int(pin)` hors de tout `try`. Le fichier de logging reste propre, mais stderr contient `ValueError: invalid literal for int() with base 10: '12a4'`. Cette ligne irait dans le fichier de cron.
- Remplacement, fin de l. 236 : « Pour une donnée secrète, attrape l'erreur et écris `logger.error` avec un message à toi, sans la valeur ni `logger.exception`. Si tu ne l'attrapes pas, son traceback montre aussi la valeur. »
- Ajout, fin de l. 246 : « Ce fichier demande donc les mêmes précautions que `night.log`. »

**I2. l. 201 : le risque de lecture par d'autres est annoncé, sans aucune protection.**
- La leçon ne dit rien des permissions. Preuve : `night.log` est créé en `-rw-r--r--` lors du rejeu, donc lisible par les autres comptes (umask de ce Mac ; Ubuntu non testé).
- La page OWASP déjà citée (`f10abd93b63b5881`) le demande : « The privileges to read log data should be restricted and reviewed periodically ». `chmod 600` est déjà employé au module 0.2, chapitre 4.
- Ajout après la liste (l. 207) : « Sur un serveur partagé, réserve aussi le fichier à ton compte : `chmod 600 night.log`. Les lancements suivants gardent ce réglage. » Il faut ajouter le fait à `sources.yaml`, avec le renvoi `[^owasp-logging]`, et relever `ls -l` avant et après.

**I3. l. 244 : « chemin complet » sans exemple, alors que `~` échoue.**
- Awa tape `~/…` depuis le module 0.0, et le glossaire classe `~` parmi les paths absolus. Elle écrira donc `filename="~/frais-logging/night.log"`.
- Preuve : `FileNotFoundError: [Errno 2] No such file or directory: '…/exp-logging/~/frais-logging/night.log'`. Le programme s'arrête avant le premier log.
- Remplacement : « Donne donc un chemin complet à `filename`, qui commence par `/` : », puis un bloc `filename="/home/awa/frais-logging/night.log",`, puis « Remplace `awa` par ton nom d'utilisateur (`whoami` l'affiche). N'écris pas `~` : c'est le shell qui le comprend, pas `basicConfig`. »

**I4. l. 331 : l'énoncé du mini-exercice 2 ne dit pas d'où vient le masquage.**
- La solution importe `mask_phone` depuis `mask.py`, mais l'énoncé dit seulement « le numéro masqué ». Qui n'a fait que lire l'exemple 3 obtient `ModuleNotFoundError` avec la solution.
- L'énoncé ne dit pas non plus où mettre `basicConfig`, ni quel niveau donner à l'erreur.
- Remplacement : « Dans `refunds.py`, remplace les trois `print` par des logs, écrits dans `refunds.log`, avec le seuil `DEBUG`. Réutilise `mask_phone`, du fichier `mask.py` de l'exemple 3. Le détail de chaque remboursement montre l'identifiant et le numéro masqué. Un montant illisible doit laisser son traceback. »

**I5. l. 265-277 : l'erreur `--- Logging error ---` révèle les valeurs, et un seul sens est montré.**
- a) Le message d'erreur se termine par `Arguments: (…)`, en clair. Preuve : avec `l.error("fin", pin)`, stderr affiche `Arguments: ('12a4',)`. Dans une leçon qui interdit les secrets dans les logs, il faut le dire.
- b) La cause annoncée (« ne correspond pas ») couvre deux cas, mais le symptôme n'en montre qu'un. Avec trop de `%s`, le message devient `TypeError: not enough arguments for format string` (relevé).
- Ajout après « ce message est perdu » : « S'il y a trop de `%s`, tu lis `not enough arguments for format string`. Les valeurs s'affichent aussi en clair, à la ligne `Arguments:` : une raison de plus de ne jamais y passer un secret. »

## Mineur

**M1. l. 88 : condition perdue (défaut 2).** « Le premier réglage gagne, et les suivants sont ignorés » porte un renvoi, mais la source ajoute « unless the keyword argument force is set to True ». Le journal connaît l'exception, la leçon non. Remplacement : « Sauf option spéciale, le premier réglage gagne et les suivants sont ignorés ».

**M2. l. 217-219 : `mask_phone` ne masque pas un numéro très court.** Relevé : `"34"` donne `'34'` et `"7"` donne `'7'`. Un entier lève `TypeError`. Ajout l. 230 : « Cette fonction suppose un numéro complet, sous forme de texte. Un texte de un ou deux caractères ne serait pas masqué. »

**M3. l. 372 : la solution fait le travail principal dans l'argument d'un log.** `logger.info("total : %s FCFA", total_refunds(REFUNDS))` marche. Mais supprimer cette ligne de log supprimerait tout le traitement, et l'exemple 2 sépare les deux (l. 157-158). Remplacement : `total = total_refunds(REFUNDS)`, puis `logger.info("total : %s FCFA", total)`.

**M4. l. 254-257 : extrait coupé sans le montrer.** Le vrai écran affiche ensuite le traceback de T-103 (relevé 07, confirmé). Ajoute une ligne `…` à la fin du bloc, comme dans la solution du mini-exercice 2.

**M5. l. 297 : la règle de choix s'arrête avant la fin (défaut 5).** Rien ne conduit à `INFO` ni à `DEBUG`. Ajout : « Sinon, `INFO` pour une étape terminée, `DEBUG` pour un détail. »

**M6. l. 181 : « peut s'ajouter » est vague.** Je m'attends à ce que 3.11 et 3.12 affichent toujours cette ligne ici, car l'appel n'occupe qu'une partie de la ligne. C'est ma connaissance, pas un relevé. Python 3.13.15 donne la même sortie que 3.14. Garde « peut » tant que 3.12 n'est pas relevé, et ajoute : « Le reste ne change pas. »

**M7. l. 137 et 142 : données non fiables écrites dans un log.** La même page OWASP demande de nettoyer les retours à la ligne, car une valeur saisie peut fabriquer une fausse ligne de log. Ce n'est pas exigible à ce niveau. Une phrase facultative suffit : « Une valeur venue de l'extérieur peut contenir un retour à la ligne, et créer une fausse ligne dans le fichier. »

**M8. l. 203 : renvoi mal placé.** La phrase sur les mots de passe et les données bancaires n'a pas de renvoi ; seul celui de la phrase sur les téléphones suit. C'est toléré par la règle « un renvoi par paragraphe ». « Organisation connue pour ses guides de sécurité » n'est pas sourcé. Remplacement : « L'OWASP publie des guides de sécurité. »

**M9. Glossaire.** `logging`, `logger` et `niveau de log` étaient absents de `docs/glossaire.md` quand je l'ai consulté. Ils sont proposés au journal, avec des définitions justes. « log » est noté module 4.7 alors que le terme est employé dès le 0.2 et défini ici. À régler à l'assemblage ; `docs/glossaire.md` a été modifié par quelqu'un d'autre pendant ma relecture.

## Vérifié et juste

- **Faits f1 à f21.** Relus contre le tableau des faits et, pour les phrases à proximité faible, contre le texte des pages. Les phrases ne disent pas plus que les citations, sauf M1.
- **Commandes, Python 3.14.** Exemple 1 (3 lignes puis 5), exemple 2 (`5577`, traceback ligne 24), écriture à la suite en `DEBUG`, exemple 3, piège `logging.info` (fichier absent), `--- Logging error ---`, mini-exercice 2 avant et après : conformes.
- **Python 3.13.15.** Rejoués : l'exemple 2, `--- Logging error ---` et le fichier nommé `logging.py`. Même comportement.
- **Renvois internes.** cron part du dossier personnel, `>> … 2>&1` et `*.log` sont bien au module 0.2 ; `__main__` est bien au 0.1, chapitre 17.
- **Schéma, vu en image.** Juste, lisible, 7 éléments, texte alternatif complet. La plateforme affiche les images sur fond blanc. Sur un fond sombre (GitHub), « seuil : level = INFO » et « Plus haut = plus grave » tombent à un contraste d'environ 2,5:1. Les schémas déjà publiés du module emploient les mêmes couleurs : à traiter globalement, pas ici.
- **Format.** Les 17 bloquants de `contenu.py` portent tous sur le front matter et les sections de chapitre, absents par nature d'une leçon seule. Aucun ne vise la notion.
- **Licences.** Je n'ai vu aucun passage recopié. OWASP est noté CC BY-SA 4.0 dans `sources.yaml`, donc compatible.
- **Périmètre.** Respecté : `caplog` et les sorties multiples tiennent en une phrase chacun.

## Non vérifié

- Python 3.11 et 3.12 : absents de cette machine. Les repères `^` annoncés l. 181 ne sont donc pas relevés.
- Ubuntu et WSL : tout a été joué sous macOS, y compris les permissions par défaut de `night.log`.
- cron réel : pas lancé. Le départ depuis le dossier personnel vient du module 0.2.
- Relevés 05, 10, 13, 16 et 17 (seuil `WARNING`, autre dossier, assemblage retardé, sans `basicConfig`, logger dans `fees.py`) : lus et cohérents avec la leçon, pas rejoués.
- Pages en ligne : j'ai travaillé sur les copies de `fabrication/pages/`, sans recharger les sites ni contrôler la mention de licence d'OWASP.
- Rendu de la leçon sur la plateforme (`visuel.py`) : pas lancé.

Mes essais sont dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch3/exp-logging/`. Je n'ai modifié aucun fichier du dépôt et n'ai fait aucun commit.
