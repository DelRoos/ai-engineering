# Journal de production — 0.1/variables-classe

## Recherche

- **Décisions** : Utilisation de la source primaire officielle Python 3 : le tutoriel officiel (`9. Classes`, sections `9.1 A Word About Names and Objects`, `9.3.2 Class Objects`, `9.3.3 Instance Objects`, `9.3.5 Class and Instance Variables`, `9.4 Random Remarks`), lu via `outils/production/lire_page.py`.
- **Écarté** : Blogs tiers ou détails avancés sur les descripteurs et `__dict__` (hors programme de cette notion d'introduction).
- **Doutes** : Aucun.

## Extraction

- **Décisions** : Extraction de 10 faits vérifiables (`f1` à `f10`) avec citations exactes depuis `classes.html`.
- **Écarté** : Les méthodes de classe (`@classmethod`) et méthodes statiques (`@staticmethod`), qui font l'objet de la leçon suivante (`methodes-classe-statiques`), ainsi que l'héritage (`9.5`).
- **Doutes** : Aucun.

## Plan

- **Décisions** : Fil rouge des plateaux de beignets de Fatou à Sandaga (Dakar) avec `currency`, `discount` et `sales_log`. Schéma SVG montrant l'ordre de recherche instance -> classe et le masquage par une variable d'instance. Deux exemples exécutables progressifs : partage/masquage puis piège de la variable de classe mutable.
- **Écarté** : Cas de `del obj.attr` développé en détail dans les exemples (mentionné brièvement dans la section Erreurs fréquentes).
- **Doutes** : Aucun.

## Rédaction

- **Décisions** : Français B1 avec tutoiement et phrases courtes. Deux exemples autonomes exécutables, deux erreurs fréquentes, et deux mini-exercices pratiques (Agent Mobile Money à Dakar/Abidjan, et correction d'un bug de liste partagée dans un restaurant à Cotonou).
- **Écarté** : Discussion sur les `dataclasses` et `field(default_factory=list)` (vus plus tard en `dataclasses`).
- **Doutes** : Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, les données attachées à une classe et à ses objets se répartissent… » | f1 |
| « Une variable d'instance (instance variable) stocke une donnée propre… » | f1 |
| « Une variable de classe (class variable) stocke une donnée partagée… » | f1 |
| « Elle vit alors dans l'espace de nommage de la classe. » | f2 |
| « Quand tu écris stand.discount pour lire un attribut, Python suit un ordre précis. » | f5 |
| « Il regarde d'abord si discount existe sur l'instance stand elle-même. » | f5 |
| « Si l'instance ne possède pas cet attribut, Python remonte vers la classe… » | f10 |
| « Il lit alors discount dans l'espace de nommage de la classe. » | f2 |
| « Pour changer la valeur commune à tous les objets, tu dois modifier… » | f3 |
| « Quand tu écris stand_2.discount = 50, Python crée un nouvel attribut… » | f4 |
| « Cet attribut d'instance masque désormais la variable de classe pour stand_2… » | f5 |
| « Si tu places une liste ou un dictionnaire directement dans la classe… » | f6, f7 |
| « Par effet d'aliasing, chaque nouvelle vente ajoutée sur un plateau… » | f9 |
| « La solution consiste à réserver les variables de classe aux valeurs immuables… » | f8 |
