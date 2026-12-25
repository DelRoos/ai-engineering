# Journal de production — `0.1/bibliotheque-standard`

## Plan

- **Décisions** :
  - Utiliser le fil rouge de Koffi, coordinateur de livraisons de mangues dans une coopérative à Abidjan, puis Nadia à Cotonou pour le premier mini-exercice.
  - Regrouper `math` et `random` autour de l'idée de la bibliothèque standard (« piles incluses », sans `pip` ni connexion) et de l'usage sûr de ses fonctions numériques et aléatoires.
  - Inclure les fonctions demandées : `math.ceil`, `math.floor`, `round()` vs `ceil`/`floor`, `math.sqrt`, `math.pi`, `math.isclose` (avec le cas `abs_tol` pour `0.0`), `random.randint`, `random.choice`, `random.sample`, `random.shuffle` en place, `random.seed` et la redirection vers `secrets` pour la sécurité.
- **Écarté** :
  - Les fonctions statistiques (`statistics`), les dates (`datetime`) et `decimal`, qui ont chacune leur propre leçon dans le chapitre 18.
  - Les distributions statistiques avancées de `random` (`gauss`, `betavariate`, etc.), hors objectif `O6` à ce stade.
- **Doutes** : aucun ; tous les faits sont sourcés sur la documentation officielle Python 3.

## Rédaction

- **Décisions** :
  - Analogie de la trousse de secours dans le coffre d'une voiture, avec sa limite (ne remplace pas un garage spécialisé pour l'IA, où `pip` servira).
  - Trois exemples progressifs : (1) calcul de caisses et géométrie (`ceil`, `floor`, `sqrt`, `pi`), (2) comparaison de flottants (`isclose` et `abs_tol`) et piège de `round()`, (3) contrôle qualité et tournée avec `seed`, `randint`, `choice`, `sample`, `shuffle`.
  - Schéma SVG `assets/bibliotheque-standard-schema.svg` (`viewBox="0 0 360 360"`, police >= 14 px, bordure pointillée + couleur pour `secrets`).
- **Écarté** :
  - Aucun bloc non exécutable nécessaire : tous les blocs Python tournent de façon autonome.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python est livré avec une grande boîte à outils appelée la bibliothèque standard… » | f1 |
| « Elle suit la philosophie « piles incluses » (batteries included). » | f1 |
| « Dès que Python est installé sur ton ordinateur, ces modules sont déjà présents. » | f1 |
| « Tu les importes simplement avec import, sans utiliser pip et sans connexion internet. » | règle de la formation |
| « Les fonctions intégrées dir(math) et help(math) affichent la liste des fonctions… » | f21 |
| « Le module math donne accès aux fonctions mathématiques courantes et aux constantes… » | f2 |
| « Sauf mention contraire, ses fonctions renvoient des nombres à virgule (float). » | f3 |
| « Elles ne fonctionnent pas avec les nombres complexes, ce qui permet de repérer plus tôt… » | f2 |
| « La fonction math.ceil(x) (plafond) renvoie le plus petit entier supérieur ou égal à x… » | f4 |
| « À l'inverse, math.floor(x) (plancher) renvoie le plus grand entier inférieur ou égal à x… » | f5 |
| « De plus, lorsqu'un nombre tombe exactement à mi-chemin (.5), round() arrondit vers le chiffre pair… » | f6 |
| « Ainsi, round(2.5) donne 2, tandis que round(3.5) donne 4. » | f6 |
| « La fonction math.sqrt(x) calcule la racine carrée de x… » | f8 |
| « La constante math.pi donne la valeur de pi (3.141592…)… » | f9 |
| « La fonction math.isclose(a, b) vérifie si a et b sont proches… » | f10 |
| « Par défaut, rel_tol vaut 1e-09 (environ neuf chiffres décimaux) et abs_tol vaut 0.0. » | f10b |
| « Avec la tolérance par défaut (rel_tol < 1.0), abs(x) reste supérieur à rel_tol * abs(x)… » | f11 |
| « Ajoute dans ce cas un écart absolu positif, par exemple abs_tol=1e-09. » | f11 |
| « Le module random repose donc sur un générateur pseudo-aléatoire (pseudo-random)… » | f12 |
| « random.randint(a, b) tire un entier N tel que a <= N <= b. » | f13 |
| « random.choice(seq) choisit un élément au hasard dans une séquence non vide. » | f14 |
| « random.sample(population, k) renvoie une nouvelle liste de k éléments tirés sans remise. » | f15 |
| « Chaque position de la séquence n'est choisie qu'une seule fois, et la liste d'origine reste intacte. » | f15 |
| « random.shuffle(x) mélange la liste x en place. » | f16 |
| « Sans réglage, Python initialise le générateur avec l'heure système ou une source fournie… » | f22 |
| « Cette valeur s'appelle une seed (en français : graine) : elle fixe le point de départ… » | f17 |
| « En réutilisant la même seed, ton script reproduit la même suite d'une exécution à l'autre. » | f17 |
| « Depuis Python 3.11, cette graine doit être None, un entier, un flottant, une chaîne… » | f18 |
| « Le module random utilise l'algorithme Mersenne Twister, qui est entièrement déterministe. » | f12 |
| « N'utilise donc jamais random pour créer un mot de passe, un code PIN ou un jeton… » | f19 |
| « Pour tout besoin de sécurité, importe le module secrets de la bibliothèque standard. » | f20 |
| « Ce module s'appuie sur la source d'aléa la plus sûre fournie par ton système d'exploitation. » | f23 |
| « Il offre par exemple secrets.choice() pour tirer un caractère ou secrets.token_hex()… » | f24, f25 |
| « …appelle random.shuffle(drivers) seul sur sa ligne, ou utilise random.sample(drivers, k=len(drivers))… » | f16, f15 |
| « Symptôme : math.sqrt(-4) ou random.sample(["A", "B"], k=5) lève ValueError, et random.choice([]) lève IndexError. » | f8b, f15b, f14 |
| « Cause : math.sqrt refuse les nombres négatifs, random.sample refuse de tirer plus d'éléments… » | f8b, f15b, f14 |
