# Tableau des faits — dates-heures

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Pour résoudre ce problème, Python fournit le module dans sa bibliothèque standard. | `python-doc-datetime` | f1 | The datetime module supplies classes for manipulating dates and times. | 29% |
| | |  | f8 | This function is preferred over today() and utcnow(). | 14% |
| 2 | ### Les quatre briques de base de Le module repose sur quatre types complémentaires : - ** ** représente un jour du calendrier grégorien. | `python-doc-datetime` | f2 | An idealized naive date, assuming the current Gregorian calendar always was, and always will be, in effect. Attributes: year, month, and day. | 36% |
| | |  | f5 | An idealized time, independent of any particular day, assuming that every day has exactly 24*60*60 seconds. | 18% |
| 3 | Tous ces objets sont **immuables** (*immutable*). | `python-doc-datetime` | f3 | A date object is immutable; all operations produce a new object | 75% |
| | |  | f18 | Objects of the date type are always naive. | 25% |
| 4 | Il en va de même pour deux , à condition de ne pas mêler naïf et aware (voir plus bas). | `python-doc-datetime` | f19 | Order comparison between naive and aware datetime objects raises TypeError. | 25% |
| | |  | f10 | A timedelta object represents a duration, the difference between two datetime or date instances. | 12% |
| 5 | En sens inverse, réunit une et un en un . | `python-doc-datetime` | f1 | The datetime module supplies classes for manipulating dates and times. | 0% |
| | |  | f2 | An idealized naive date, assuming the current Gregorian calendar always was, and always will be, in effect. Attributes: year, month, and day. | 0% |
| 6 | Pour lire la date du jour sur ta machine, appelle la **méthode de classe** (*class method*) . | `python-doc-datetime` | f14 | date, datetime, and time objects all support a strftime(format) method, to create a string representing the time under the control of an explicit format string. | 33% |
| | |  | f2 | An idealized naive date, assuming the current Gregorian calendar always was, and always will be, in effect. Attributes: year, month, and day. | 22% |
| 7 | Pour obtenir la date et l'heure locales actuelles, appelle . | `python-doc-datetime` | f7 | If tz is not None, it must be an instance of a tzinfo subclass, and the current date and time are converted to tz’s time zone. | 50% |
| | |  | f21 | If you merely want to attach a timezone object tz to a datetime dt without adjustment of date and time data, use dt.replace(tzinfo=tz). | 33% |
| 8 | La documentation officielle préfère à et à , dépréciée depuis Python 3.12. | `python-doc-datetime` | f8 | This function is preferred over today() and utcnow(). | 50% |
| | |  | f24 | Deprecated since version 3.12: Use datetime.now() with UTC instead. | 50% |
| 9 | Le type stocke en interne des jours ( ), des secondes ( ) et des microsecondes ( ). | `python-doc-datetime` | f11 | Only days, seconds and microseconds are stored internally. | 67% |
| | |  | f18 | Objects of the date type are always naive. | 17% |
| 10 | Quand tu soustrais deux ou deux , Python renvoie un . | `python-doc-datetime` | f4 | Return the current local date. | 20% |
| | |  | f7 | If tz is not None, it must be an instance of a tzinfo subclass, and the current date and time are converted to tz’s time zone. | 20% |
| 11 | Enfin, quand tu ajoutes un à une date, Python gère seul les fins de mois et les années bissextiles. | `python-doc-datetime` | f2 | An idealized naive date, assuming the current Gregorian calendar always was, and always will be, in effect. Attributes: year, month, and day. | 18% |
| | |  | f3 | A date object is immutable; all operations produce a new object | 9% |
| 12 | Elle écrit toujours du plus grand au plus petit : pour une date. | `python-doc-datetime` | f18 | Objects of the date type are always naive. | 40% |
| | |  | f2 | An idealized naive date, assuming the current Gregorian calendar always was, and always will be, in effect. Attributes: year, month, and day. | 20% |
| 13 | Pour un instant complet, elle place la lettre entre le jour et l'heure : . | `python-doc-datetime` | f21 | If you merely want to attach a timezone object tz to a datetime dt without adjustment of date and time data, use dt.replace(tzinfo=tz). | 29% |
| | |  | f2 | An idealized naive date, assuming the current Gregorian calendar always was, and always will be, in effect. Attributes: year, month, and day. | 14% |
| 14 | Chaque objet ou possède la méthode qui renvoie cette chaîne normalisée. | `python-doc-datetime` | f14 | date, datetime, and time objects all support a strftime(format) method, to create a string representing the time under the control of an explicit format string. | 43% |
| | |  | f12 | Return a string representing the date in ISO 8601 format, YYYY-MM-DD: | 29% |
| 15 | En sens inverse, et reconstruisent l'objet depuis une chaîne ISO 8601. | `python-doc-datetime` | f12 | Return a string representing the date in ISO 8601 format, YYYY-MM-DD: | 50% |
| | |  | f13 | Return a datetime corresponding to a date_string in any valid ISO 8601 format, with the following exceptions: | 38% |
| 16 | Tu utilises alors deux méthodes complémentaires : - ** ** transforme un objet , ou en texte selon un modèle explicite. | `python-doc-datetime` | f14 | date, datetime, and time objects all support a strftime(format) method, to create a string representing the time under the control of an explicit format string. | 27% |
| | |  | f10 | A timedelta object represents a duration, the difference between two datetime or date instances. | 18% |
| 17 | Voici les codes les plus courants pour construire ce modèle : \| Code \| Signification \| Exemple \| \| --- \| --- \| --- \| \| \| Année sur quatre chiffres \| \| \| \| Mois sur deux chiffres \| \| \| \| Jour du mois su… | `python-doc-datetime` | f16 | Day of the month as a zero-padded decimal number. | 23% |
| | |  | f2 | An idealized naive date, assuming the current Gregorian calendar always was, and always will be, in effect. Attributes: year, month, and day. | 18% |
| 18 | Un objet **naïf** (*naive*) ressemble à ce ticket incomplet : il ignore son fuseau horaire. | `python-doc-datetime` | f2 | An idealized naive date, assuming the current Gregorian calendar always was, and always will be, in effect. Attributes: year, month, and day. | 44% |
| | |  | f17 | Date and time objects may be categorized as “aware” or “naive” depending on whether or not they include time zone information. | 44% |
| 19 | Son attribut vaut , ou sa méthode renvoie . | `python-doc-datetime` | f4 | Return the current local date. | 25% |
| | |  | f7 | If tz is not None, it must be an instance of a tzinfo subclass, and the current date and time are converted to tz’s time zone. | 25% |
| 20 | Les objets sont d'ailleurs toujours naïfs. | `python-doc-datetime` | f18 | Objects of the date type are always naive. | 75% |
| | |  | f3 | A date object is immutable; all operations produce a new object | 25% |
| 21 | À l'inverse, un objet **aware** (conscient de son fuseau) porte une information de fuseau horaire. | `python-doc-datetime` | f17 | Date and time objects may be categorized as “aware” or “naive” depending on whether or not they include time zone information. | 62% |
| | |  | f2 | An idealized naive date, assuming the current Gregorian calendar always was, and always will be, in effect. Attributes: year, month, and day. | 38% |
| 22 | Sa méthode ne renvoie jamais . | `python-doc-datetime` | f4 | Return the current local date. | 33% |
| | |  | f7 | If tz is not None, it must be an instance of a tzinfo subclass, and the current date and time are converted to tz’s time zone. | 33% |
| 23 | Cette horloge mondiale de référence s'appelle **UTC** (*Coordinated Universal Time*, temps universel coordonné). | `python-doc-datetime` | f9 | As such, the recommended way to create an object representing the current time in UTC is by calling datetime.now(timezone.utc). | 18% |
| | |  | f20 | The timezone class is a subclass of tzinfo, each instance of which represents a time zone defined by a fixed offset from UTC. | 18% |
| 24 | Pour obtenir l'instant présent en UTC, appelle . | `python-doc-datetime` | f9 | As such, the recommended way to create an object representing the current time in UTC is by calling datetime.now(timezone.utc). | 40% |
| | |  | f8 | This function is preferred over today() and utcnow(). | 20% |
| 25 | La classe représente des décalages fixes par rapport à UTC. | `python-doc-datetime` | f20 | The timezone class is a subclass of tzinfo, each instance of which represents a time zone defined by a fixed offset from UTC. | 50% |
| | |  | f2 | An idealized naive date, assuming the current Gregorian calendar always was, and always will be, in effect. Attributes: year, month, and day. | 17% |
| 26 | Depuis Python 3.11, la constante du module ( ou puis ) désigne ce même objet. | `python-doc-datetime` | f8 | This function is preferred over today() and utcnow(). | 25% |
| | |  | f24 | Deprecated since version 3.12: Use datetime.now() with UTC instead. | 25% |
| 27 | Pour les fuseaux horaires réels des pays et des villes, utilise le module . | `python-doc-zoneinfo` | f22 | The zoneinfo module provides a concrete time zone implementation to support the IANA time zone database as originally specified in PEP 615. | 43% |
| | |  | f23 | If neither system data nor tzdata are available, all calls to ZoneInfo will raise ZoneInfoNotFoundError. | 0% |
| 28 | Sa classe s'appuie sur la base internationale IANA. | `python-doc-zoneinfo` | f22 | The zoneinfo module provides a concrete time zone implementation to support the IANA time zone database as originally specified in PEP 615. | 80% |
| | |  | f23 | If neither system data nor tzdata are available, all calls to ZoneInfo will raise ZoneInfoNotFoundError. | 40% |
| 29 | Contrairement à , gère les changements d'heure d'été et d'hiver. | `python-doc-zoneinfo` | f29 | handle daylight saving time transitions with no further intervention: | 67% |
| | |  | f22 | The zoneinfo module provides a concrete time zone implementation to support the IANA time zone database as originally specified in PEP 615. | 0% |
| 30 | Pour convertir un aware vers un autre fuseau, appelle . | `python-doc-datetime` | f17 | Date and time objects may be categorized as “aware” or “naive” depending on whether or not they include time zone information. | 33% |
| | |  | f21 | If you merely want to attach a timezone object tz to a datetime dt without adjustment of date and time data, use dt.replace(tzinfo=tz). | 33% |
| 31 | En revanche, colle une étiquette de fuseau sans modifier l'heure affichée. | `python-doc-datetime` | f7 | If tz is not None, it must be an instance of a tzinfo subclass, and the current date and time are converted to tz’s time zone. | 29% |
| | |  | f21 | If you merely want to attach a timezone object tz to a datetime dt without adjustment of date and time data, use dt.replace(tzinfo=tz). | 29% |
| 32 | Sous Windows, le système ne fournit pas toujours la base IANA par défaut. | `python-doc-zoneinfo` | f23 | If neither system data nor tzdata are available, all calls to ZoneInfo will raise ZoneInfoNotFoundError. | 62% |
| | |  | f22 | The zoneinfo module provides a concrete time zone implementation to support the IANA time zone database as originally specified in PEP 615. | 38% |
| 33 | Sans données système ni paquet , lève l'exception . | `python-doc-zoneinfo` | f23 | If neither system data nor tzdata are available, all calls to ZoneInfo will raise ZoneInfoNotFoundError. | 60% |
| | |  | f22 | The zoneinfo module provides a concrete time zone implementation to support the IANA time zone database as originally specified in PEP 615. | 0% |
| 34 | Pour un projet compatible avec Windows, ajoute aux dépendances avec . | `python-doc-zoneinfo` | f23 | If neither system data nor tzdata are available, all calls to ZoneInfo will raise ZoneInfoNotFoundError. | 20% |
| | |  | f22 | The zoneinfo module provides a concrete time zone implementation to support the IANA time zone database as originally specified in PEP 615. | 0% |
| 35 | **Cause :** L'un des deux objets est naïf et l'autre est aware. | `python-doc-datetime` | f19 | Order comparison between naive and aware datetime objects raises TypeError. | 29% |
| | |  | f3 | A date object is immutable; all operations produce a new object | 14% |
| 36 | Si tu pars d'un objet naïf dont tu connais la ville, attache le fuseau avec . | `python-doc-datetime` | f2 | An idealized naive date, assuming the current Gregorian calendar always was, and always will be, in effect. Attributes: year, month, and day. | 22% |
| | |  | f5 | An idealized time, independent of any particular day, assuming that every day has exactly 24*60*60 seconds. | 22% |
| 37 | **Cause :** Le modèle passé en second argument ne correspond pas exactement à la chaîne. | `python-doc-datetime` | f15 | Parse a string into an object given a corresponding format | 25% |
| | |  | f12 | Return a string representing the date in ISO 8601 format, YYYY-MM-DD: | 12% |
| 38 | Confondre (deux chiffres) et (quatre chiffres) provoque aussi cette erreur. | `python-doc-datetime` | f10 | A timedelta object represents a duration, the difference between two datetime or date instances. | 14% |
| | |  | f16 | Day of the month as a zero-padded decimal number. | 14% |

## Termes en gras absents du glossaire

- `date(year, month, day)`
- `time(hour, minute, second)`
- `timedelta(...)`
- immuables
- `.strftime(format)`
- `datetime.strptime(texte, format)`
- naïf
- aware

## Sorties de commande sans date de relevé

- aucune
