# Journal de production — 0.1 / polymorphisme

## Plan

### Décisions
- Ancrer la leçon dans le fil rouge du module (`0.1/fiche.md`) : Fatou au marché de Sandaga à Dakar et son neveu Ibrahima qui encaisse les paiements (`CashPayment`, `WavePayment`, `OrangeMoneyPayment`, `GiftVoucher`) et calcule les livraisons (`MotoDelivery`, `WalkDelivery`, `TricycleDelivery`).
- Couvrir les points demandés pour `O6` : remplacement des cascades `if isinstance(...)` par un appel polymorphe unique, résolution dynamique des méthodes redéfinies par héritage, *duck typing* sans héritage commun, lien avec `typing.Protocol` et `ABC`, et gestion d'objets incompatibles en style EAFP (`try` / `except AttributeError`) plutôt que LBYL.

### Écarté
- Le polymorphisme par surcharge d'opérateurs (`__add__`, `__lt__`) ou `functools.singledispatch`, afin de rester centré sur le polymorphisme de méthodes et le *duck typing* en 1 200 à 2 000 mots.
- La création complète d'une `ABC` ou d'un `Protocol` avec `@runtime_checkable`, déjà traitée dans `classes-abstraites`.

### Doutes
- Aucun : tous les faits techniques proviennent des documentations officielles `glossary`, `tutorial/classes` et `typing` lues via `lire_page.py`.

## Rédaction

### Décisions
- Introduire trois nouveaux termes (`polymorphisme`, `duck typing`, `EAFP`, plus mention de `LBYL`) définis dès leur première apparition selon les catégories du glossaire.
- Utiliser trois exemples progressifs et exécutables seuls : `PaymentMethod(ABC)` remplaçant une cascade `if isinstance(...)` ; `Payable(Protocol)` avec `WavePayment` et `GiftVoucher` sans héritage commun ; calcul de frais de livraison en style EAFP interceptant `AttributeError`.
- Construire `assets/polymorphisme-schema.svg` en `viewBox="0 0 360 320"` avec police >= 14 px et couleurs moyennes compatibles clair/sombre, reprenant exactement les classes des exemples (`CashPayment`, `WavePayment`, `GiftVoucher`).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le polymorphisme consiste à appeler la même méthode sur des objets de classes différentes, sans tester leur type au préalable. » | f1, f2 |
| « Chaque objet exécute alors le comportement propre à sa classe. » | f7 |
| « Dans une hiérarchie avec héritage, plusieurs sous-classes peuvent redéfinir une méthode héritée de leur classe parente. » | f7 |
| « En Python, toutes les méthodes sont résolues dynamiquement à l'exécution. » | f7 |
| « Autrement dit, même si une fonction ou une méthode parente manipule un objet générique, c'est toujours la version de la sous-classe réelle qui s'exécute. » | f7 |
| « En Python, l'héritage commun n'est même pas obligatoire. » | f1 |
| « Python pratique le duck typing. Ce style de programmation ne vérifie pas le type d'un objet avant d'agir. » | f1 |
| « Il part d'un principe simple : « si un objet marche comme un canard et cancane comme un canard, alors c'est un canard ». » | f1 |
| « Concrètement, si une classe possède une méthode pay(amount) compatible, checkout() l'accepte aussitôt. » | f1 |
| « Peu importe que cette classe hérite de PaymentMethod ou non. » | f1 |
| « Cette souplesse évite les tests rigides avec type() ou isinstance(). » | f2 |
| « En effet, isinstance(obj, Classe) ne renvoie True que si l'objet provient de cette classe ou d'une de ses sous-classes... » | f8 |
| « Un Protocol décrit les méthodes attendues pour un type checker statique sans imposer d'héritage aux classes : c'est le sous-typage structurel. » | f9 |
| « Ainsi, une classe abstraite (ABC) impose un contrat explicite par héritage, tandis que Protocol vérifie le contrat par la forme de l'objet. » | f6, f9 |
| « En Python, deux styles s'opposent face à ce risque. » | f3, f5 |
| « Le premier style s'appelle LBYL (Look Before You Leap, « regarder avant de sauter »). Il consiste à tester des préconditions avec de nombreux if... » | f5 |
| « Le second style, typique de Python, s'appelle EAFP (Easier to Ask for Forgiveness than Permission)... » | f4 |

### Corrections après relecture expert
- **Majeurs** :
  - `assets/polymorphisme-schema.svg` : remplacé `Payment` par `PaymentMethod` dans les boîtes `CashPayment` et `WavePayment`, et élargi le `viewBox` à `0 0 400 320` pour conserver une police >= 14 px sans débordement.
  - `lecon.mdx` : retiré `# type: ignore[attr-defined]` (notion non enseignée) ; renommé `encaisser` en `collect_payment` ; séparé la définition générale du polymorphisme (`python-doc-tutorial-classes`) du style *duck typing* (`python-doc-glossary`).
  - Termes hors glossaire (`polymorphisme`, `duck typing`, `EAFP`, `LBYL`) : la modification de `docs/glossaire.md` étant exclue du périmètre de cette tâche, la liste complète des entrées à ajouter est rapportée au coordinateur.
- **Mineurs** :
  - Supprimé les renvois répétés dans un même paragraphe, ajusté la traduction du proverbe *duck typing* sans guillemets littéraux, précisé « à l'exécution » pour `checkout()`, supprimé la précision non sourcée sur `hasattr()`, expliqué `type(item).__name__` sous l'exemple 3, raccourci les 2 phrases de 21 mots, et ajouté une boucle de test avec sortie `text` dans la solution du mini-exercice 1.
  - Note : le bloc Python de l'Exemple 1 fait 41 lignes (dont 3 classes et la fonction `checkout`), ce qui reste lisible et clair ; toutes les sorties ont été re-vérifiées par exécution réelle via `contenu.py --executer`.
| « Si l'objet ne possède pas cette méthode, Python lève AttributeError, que tu peux attraper avec try / except. » | f4 |
