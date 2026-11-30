# Tâche : le plan d'une leçon

Tu ne rédiges **pas** encore la leçon. Tu décides de son contenu, en quelques lignes par partie. Une
erreur de direction coûte une ligne ici, et une leçon entière plus tard.

<<contexte>>

## Matière disponible

Le dossier de recherche `<<dossier>>/sources.yaml` est la **seule** source de faits. Lis-le en
entier. S'il manque un fait indispensable, dis-le dans le journal (partie « Doutes ») au lieu
de l'inventer.

## Fichier à écrire : `<<dossier>>/plan.yaml`

```yaml
lecon: "<<module_id>>/<<notion_id>>"
objectif: "Ce qu'Awa saura faire à la fin, avec un verbe d'action observable (écrire, calculer, choisir, expliquer…)"
probleme_de_depart: "La situation concrète du fil rouge qui fait ressentir le besoin, en 1 ou 2 phrases"
idee_cle: "Le sujet de la leçon, un seul, en 1 ou 2 phrases"
mecanisme:                 # comment ça marche et pourquoi, pas à pas : le cœur de la leçon
  - "Étape 1 du raisonnement (ce qui se passe, et pourquoi)"
  - "Étape 2…"             # 4 à 8 étapes
analogie:
  image: "Une analogie tirée de la vie quotidienne, ou « aucune »"
  limite: "Où l'analogie s'arrête"
schema:                    # ou « aucun » si un schéma n'aide pas
  montre: "Ce que le schéma fait voir (étapes, flux, parties), en une phrase"
  elements: ["boîte ou étape 1", "étape 2", "…"]   # 8 au plus, lisibles sur un téléphone
exemples:                  # 2 ou 3, du plus simple au plus réaliste
  - description: "Exemple 1 : l'idée seule, tirée du fil rouge"
    langage: python        # python | bash | aucun
    executable: true       # le code tourne tel quel et sa sortie sera montrée
  - description: "Exemple 2 : un cas réaliste ou un piège"
    langage: python
    executable: true
erreurs:                   # 1 ou 2 erreurs fréquentes : symptôme, cause, correction
  - symptome: "Ce que l'apprenant voit"
    cause: "Pourquoi"
    correction: "Quoi changer"
mini_exercices:            # 2 : l'idée, puis un cas nouveau
  - consigne: "La petite tâche (2 à 10 minutes)"
    reponse: "La réponse attendue et le raisonnement, brièvement"
  - consigne: "…"
    reponse: "…"
a_retenir: ["3 à 5 points courts"]
notions_prealables: []     # identifiants de notions DÉJÀ enseignées (liste fournie plus haut) ; rien d'autre
termes_nouveaux:           # 3 au plus, conformes à docs/glossaire.md
  - terme: "dataset"
    categorie: A           # A : reste en anglais ; B : mot transparent
faits_utilises: [f1, f2]   # identifiants des faits de sources.yaml
resume: "Ce que la leçon enseigne, en une phrase : il sera donné aux leçons suivantes"
```

## Liste de contrôle

- Un seul sujet, traité en profondeur (la leçon fera 1 200 à 2 000 mots). Si la notion en
  contient deux, dis-le dans le journal.
- Le mécanisme explique **pourquoi**, pas seulement quoi : c'est lui qui rend la leçon fournie.
  Une liste de faits sourcés n'est pas une explication.
- Rien qui dépende d'une notion non enseignée (seule la liste « déjà enseigné » compte).
- Chaque fait de l'explication et de l'exemple vient de `faits_utilises`.
- Les exemples reprennent le fil rouge et montent en difficulté (40 lignes de code au plus
  chacun) ; le dernier montre un cas réaliste ou un piège.
- `journal.md` contient la partie « Plan » (décisions, écarté, doutes).
