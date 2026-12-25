# Journal de fabrication — `0.1/dates-heures`

## Plan

- **Décisions** : ancrer la leçon dans la logistique d'expéditions de mangues et de bissap d'Aminata entre Dakar, Abidjan et Paris. Couvrir les quatre types de `datetime` (`date`, `time`, `datetime`, `timedelta`), `date.today()` et `datetime.now()`, la norme ISO 8601 (`isoformat()` / `fromisoformat()`), `strftime()` / `strptime()`, et la distinction naïf vs *aware* avec `timezone.utc` et `ZoneInfo` (`zoneinfo`).
- **Écarté** : les sous-classes personnalisées de `tzinfo`, l'attribut `fold` pour les heures ambiguës lors du passage à l'heure d'hiver, et les spécificateurs de format avancés (`%U`, `%V`, `%G`) qui alourdiraient une leçon d'étape 0.
- **Doutes** : aucun doute technique ; tous les faits s'appuient sur la documentation officielle Python 3 (`library/datetime.html` et `library/zoneinfo.html`).

## Rédaction

- **Structure** : problème d'Aminata (tri alphabétique des `str` et fuseaux horaires) → quatre briques (`date`, `time`, `datetime`, `timedelta`) + schéma SVG + Exemple 1 → ISO 8601 (`isoformat`/`fromisoformat`) et `strftime`/`strptime` + Exemple 2 → naïf vs *aware* (analogie du ticket de car, `UTC`, `ZoneInfo`, `astimezone` vs `replace`) + `<Attention>` (`tzdata` sur Windows) + Exemple 3 → 2 `<Erreur>` → 2 `<MiniExercice>` → À retenir.
- **Écarté** : utilisation de `date.today()` ou `datetime.now()` dans les blocs exécutés par `contenu.py --executer`, car leur sortie varie selon le jour et le fuseau de la machine ; ces fonctions sont expliquées dans le texte avec référence officielle.
- **Doutes** : vérifier la longueur en mots, la limite de 20 mots par phrase et l'exécution de tous les blocs Python avec `contenu.py --executer`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour résoudre ce problème, Python fournit le module `datetime` dans sa bibliothèque standard. » | f1 |
| « Le module `datetime` repose sur quatre types complémentaires. » | f1 |
| « Tous ces objets sont **immuables** (*immutable*) : tu ne modifies pas une date sur place… » | f3 |
| « Pour lire la date du jour sur ta machine, tu appelles la **méthode de classe** (*class method*) `date.today()`. » | f4 |
| « Pour obtenir la date et l'heure locales actuelles, tu appelles `datetime.now()`. » | f7 |
| « La documentation officielle recommande `datetime.now()` plutôt que `today()` ou `utcnow()`, qui est dépréciée… » | f8 |
| « Le quatrième type est `timedelta`, qui représente une durée entre deux dates ou deux instants. » | f10 |
| « En interne, `timedelta` stocke uniquement des jours (`days`), des secondes (`seconds`) et des microsecondes (`microseconds`). » | f11 |
| « Elle écrit toujours du plus grand au plus petit : `AAAA-MM-JJ` pour une date, et `AAAA-MM-JJTHH:MM:SS`… » | f12 |
| « Chaque objet `date` ou `datetime` possède la méthode `.isoformat()` qui renvoie cette chaîne normalisée. » | f12 |
| « En sens inverse, les méthodes de classe `date.fromisoformat()` et `datetime.fromisoformat()` reconstruisent l'objet… » | f13 |
| « Quand tu dois afficher une date pour un humain (`"28/02/2026"`) ou lire un fichier existant… » | f14, f15 |
| « Le modèle assemble des codes commençant par `%` : `%Y` pour l'année sur quatre chiffres… » | f16 |
| « Un objet **naïf** (*naive*) fonctionne comme ce ticket incomplet : il ne contient aucune information de fuseau horaire… » | f17 |
| « Les objets `date` sont d'ailleurs toujours naïfs. » | f18 |
| « À l'inverse, un objet **aware** (conscient de son fuseau) porte un fuseau horaire précis… » | f17 |
| « Cette horloge mondiale de référence s'appelle **UTC** (*Coordinated Universal Time*, temps universel coordonné). » | f20 |
| « Pour obtenir l'instant présent en UTC sous forme d'objet *aware*, la documentation officielle recommande `datetime.now(timezone.utc)`. » | f9 |
| « La classe `timezone` gère des décalages fixes par rapport à UTC, avec l'attribut `timezone.utc` pour le décalage nul. » | f20 |
| « Depuis Python 3.11, l'alias `datetime.UTC` désigne aussi ce même objet. » | f20 |
| « Pour les fuseaux horaires réels des pays et des villes, utilise le module `zoneinfo` de la bibliothèque standard. » | f22 |
| « Sa classe `ZoneInfo` s'appuie sur la base internationale IANA… » | f22 |
| « Pour convertir un `datetime` *aware* vers un autre fuseau tout en gardant le même instant réel, appelle `.astimezone(tz)`. » | f21 |
| « En revanche, `.replace(tzinfo=tz)` colle une étiquette de fuseau sans modifier l'heure affichée. » | f21 |
| « Sous Windows, le système ne fournit pas toujours la base de fuseaux horaires IANA par défaut. » | f23 |
| « Si ni les données système ni le paquet `tzdata` ne sont présents, `ZoneInfo("Africa/Dakar")` lève l'exception `ZoneInfoNotFoundError`. » | f23 |
| « Dans un projet destiné à tourner aussi sous Windows, ajoute `tzdata` aux dépendances avec `pip`. » | f23 |
| « L'un des deux objets `datetime` est naïf (`tzinfo=None`) et l'autre est *aware*. » | f19 |
| « Crée toujours tes instants actuels avec `datetime.now(timezone.utc)` ou attache explicitement le fuseau… » | f9, f21 |
| « Le modèle passé en second argument ne correspond pas exactement à la chaîne. » | f15 |
