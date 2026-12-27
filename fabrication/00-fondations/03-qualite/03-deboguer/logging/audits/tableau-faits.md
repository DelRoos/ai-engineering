# Tableau des faits — logging

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Il y en a cinq, du moins grave au plus grave : \| Niveau \| Quand l'employer \| Exemple dans le service \| \| --- \| --- \| --- \| \| \| Un détail, utile pour chercher un problème \| le montant lu \| \| \| Tout se passe… | `python-logging-guide` | f2 | The software is still working as expected. | 9% |
| | |  | f4 | itself may be unable to continue running. | 9% |
| 2 | Par défaut, le seuil est . | `python-logging-guide` | f5 | The default level is WARNING, which means that only events of this severity and higher | 50% |
| | |  | f9 | If you run the above script several times, the messages from successive runs | 50% |
| 3 | Chaque ligne dit ainsi de quel fichier elle vient. | `python-logging-guide` | f7 | intuitively obvious where events are logged just from the logger name. | 14% |
| | |  | f9 | If you run the above script several times, the messages from successive runs | 14% |
| 4 | Sauf option spéciale, le premier réglage gagne et les suivants sont ignorés. | `python-logging` | f15 | This function does nothing if the root logger already has handlers | 12% |
| | |  | f13 | Logs a message with level ERROR on this logger. | 0% |
| 5 | Dans un , écrit un message de niveau et y ajoute le traceback. | `python-logging-guide` | f6 | If the logger’s level is higher than the method call’s, no | 40% |
| | |  | f12 | stack trace along with it. Call this method only from an exception handler. | 40% |
| 6 | Les anciennes lignes sont toujours là : par défaut, chaque lancement écrit **à la suite**. | `python-logging-guide` | f9 | If you run the above script several times, the messages from successive runs | 25% |
| | |  | f5 | The default level is WARNING, which means that only events of this severity and higher | 12% |
| 7 | Avec , logging attend le dernier moment pour assembler le texte. | `python-logging-guide` | f10 | Formatting of message arguments is deferred until it cannot be avoided. | 50% |
| | |  | f11 | However, computing the arguments passed to the logging method can also be | 17% |
| 8 | En général, y lit-on, un mot de passe ou des données bancaires ne s'écrivent pas tels quels dans un log. | `owasp-logging` | f17 | The following should usually not be recorded directly in the logs, but instead should be removed, masked, sanitized, hashed, or encrypted: | 30% |
| | |  | f18 | Authentication passwords | 20% |
| 9 | Limite aussi qui peut lire le fichier. | `owasp-logging` | f22 | The privileges to read log data should be restricted and reviewed periodically | 20% |
| | |  | f17 | The following should usually not be recorded directly in the logs, but instead should be removed, masked, sanitized, hashed, or encrypted: | 0% |
| 10 | Une valeur saisie peut aussi contenir un retour à la ligne, et créer une fausse ligne dans le fichier. | `owasp-logging` | f23 | Perform sanitization on all event data to prevent log injection attacks e.g. carriage return (CR), line feed (LF) and delimiter characters | 10% |
| | |  | f17 | The following should usually not be recorded directly in the logs, but instead should be removed, masked, sanitized, hashed, or encrypted: | 0% |
| 11 | reste le bon choix pour le résultat attendu par la personne qui lance la commande. | `python-logging-guide` | f14 | Display console output for ordinary | 25% |
| | |  | f1 | The logger methods are named after the level or severity of the events | 0% |
| 12 | Quand ton arrive, une sortie existe déjà : il ne fait rien, sans te prévenir. | `python-logging` | f15 | This function does nothing if the root logger already has handlers | 50% |
| | |  | f16 | will call basicConfig() automatically | 12% |

## Termes en gras absents du glossaire

- heure
- grave
- Le message part.
- Le seuil trie.
- La sortie écrit.
- un mot
- une seule fois
- à la suite
- avant
- jamais
- seul

## Sorties de commande sans date de relevé

- aucune
