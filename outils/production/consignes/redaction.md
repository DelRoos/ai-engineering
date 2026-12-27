# Tâche : rédiger une leçon

<<contexte>>

## Matière disponible

- `<<dossier>>/plan.yaml` : ce que la leçon doit contenir. Suis-le.
- `<<dossier>>/sources.yaml` : les **seuls** faits que tu peux affirmer. Tu peux en ajouter un
  tiré d'une page déjà lue (dossier `<<dossier>>/pages/`), avec sa citation exacte. Il te
  manque un fait que ces pages ne donnent pas ? Ne l'écris pas : note-le dans le journal.
- `docs/guide-pedagogique.md` § 1.4 (le rythme d'une notion), § 3 (langue) ;
  `docs/format-contenu.md` § 3 à 5 (Markdown, composants, pièges MDX). Lis-les.

## Fichier à écrire : `<<dossier>>/lecon.mdx`

Une seule notion, sans front matter, sous cette forme (guide pédagogique § 1.4). C'est une
leçon **fournie** : Awa est seule, elle doit comprendre sans chercher ailleurs.

````mdx
<Notion id="<<notion_id>>" titre="<<notion_titre>>">

Le problème : la situation du fil rouge qui fait ressentir le besoin.

Le mécanisme : l'idée, puis comment ça marche et pourquoi, pas à pas, en plusieurs
paragraphes. L'analogie développée, et où elle s'arrête. Le terme technique en gras après l'idée.
Chaque fait vérifiable porte son renvoi vers la source[^id-de-la-source].

![Texte alternatif qui décrit tout le schéma](./assets/<<notion_id>>-schema.svg)

<Exemple titre="Exemple 1 : l'idée seule">

```python title="nom.py"
# code complet, qui tourne tel quel
```

```text
la sortie exacte de ce code
```

Une ou deux phrases qui commentent la sortie.

</Exemple>

<Exemple titre="Exemple 2 : un cas réaliste ou un piège">

…

</Exemple>

<Erreur titre="Le symptôme, en quelques mots">

Symptôme, cause, correction (avec le code corrigé s'il y en a).

</Erreur>

<MiniExercice id="<<notion_id>>-1">

La consigne (vérifier l'idée).

<Solution>

La correction, avec le raisonnement.

</Solution>
</MiniExercice>

<MiniExercice id="<<notion_id>>-2">

La consigne (appliquer à un cas nouveau).

<Solution>

La correction, avec le raisonnement.

</Solution>
</MiniExercice>

#### À retenir

- 3 à 5 points courts, sans idée nouvelle.

</Notion>

[^id-de-la-source]: Éditeur, [« Titre exact »](URL exacte de sources.yaml) (langue), consultée le <<date_longue>>.
````

## Schéma (si le plan en prévoit un)

Écris le fichier `<<dossier>>/assets/<<notion_id>>-schema.svg` à la main (guide pédagogique
§ 1.7) : un SVG simple avec `viewBox`, 200 Ko au plus, 8 éléments au plus, texte de 14 px au
moins une fois réduit à 360 px de large. Couleurs moyennes lisibles sur fond clair et sombre
(pas de noir ni de blanc purs), jamais la couleur seule pour porter un sens. Pas de script, pas
de lien externe, pas d'image de texte ou de code. Le pilote vérifie le fichier et le regarde
dans la plateforme.

## Règles de rédaction

- Tutoiement. Phrases de 20 mots au plus. Français simple (niveau B1).
- **1 200 à 2 000 mots** de prose (hors code et notes), bloquant. Un seul sujet, traité en
  profondeur : le mécanisme expliqué pas à pas, 2 ou 3 exemples qui montent en difficulté, 1 ou 2
  erreurs fréquentes, 2 mini-exercices, « À retenir ».
- **Profondeur, pas remplissage** : chaque paragraphe apporte une explication, un cas ou une
  nuance. Pas de répétition, pas de phrase creuse. Une suite de faits sourcés n'est pas une
  explication : dis pourquoi.
- Phrases complètes, avec sujet et verbe. Jamais de style télégraphique.
- Termes techniques selon `docs/glossaire.md` : « un **dataset** (en français : jeu de
  données) » pour un terme anglais ; « une **liste** (*list*) » pour un mot transparent.
- Prénoms, villes, prix (FCFA) et situations d'Afrique francophone, variés et réalistes.
- Code : Python 3.11+, PEP 8, noms en anglais<<regle_commentaires>>.
- **Le code doit tourner** : le pilote exécute chaque bloc `python` et compare sa sortie au
  bloc `text` qui le suit. Écris la sortie que tu attends ; si elle diffère, le rapport te
  donnera la vraie. Chaque bloc doit tourner **seul**, sans dépendre d'un bloc précédent. Si un
  bloc ne peut pas tourner seul (un serveur, un fichier à lire, une saisie), mets juste au-dessus
  le commentaire MDX `{/* ne pas exécuter : <raison> */}`, invisible pour l'apprenant. Une **erreur volontaire** (pour montrer un message d'erreur) n'est
  pas marquée ainsi : écris dans le bloc `text` suivant la dernière ligne du message
  (`NameError: name 'Dakar' is not defined`) ; le pilote l'exécute et vérifie cette ligne.
- **Sources** : chaque fait vérifiable a un renvoi `[^id]`, mais la leçon doit rester agréable
  à lire. Place le renvoi à la fin de la phrase ou du paragraphe qui s'appuie sur la source ;
  ne répète pas le même renvoi dans un même paragraphe ; pas de renvoi sur une consigne
  pédagogique, un exemple du fil rouge ou une phrase de liaison. En bas, une définition par
  source citée, avec un **lien Markdown** (jamais une URL nue, elle déborde sur un téléphone).
- **L'objectif d'abord** : la leçon doit permettre l'objectif de la fiche. Si une source
  parle d'un outil précis (par exemple la configuration minimale d'un éditeur), ne la confonds
  pas avec ce que la formation exige (section « La machine de l'apprenant » du contexte).
- Chaque terme technique est expliqué à sa première apparition, avec des mots qu'Awa connaît.
- Ne recopie pas les sources : reformule avec tes mots (12 mots consécutifs identiques à une
  source sont refusés). Une citation courte entre « » est permise si elle est utile.
- Pièges MDX : pas de `<` ni de `{` dans le texte hors du code, pas de commentaire `<!-- -->`,
  une ligne vide avant et après chaque balise de composant.

## Défauts que les relecteurs trouvent le plus souvent (relis ta leçon contre cette liste)

1. **Renvoi qui ne prouve pas la phrase** : la page citée parle d'autre chose (le système au
   lieu du processeur, un autre pays, un autre outil). Relis la citation du fait avant de poser
   le renvoi.
2. **Condition perdue** : la source dit « si… », « en général », « peut », « aux États-Unis »,
   « nécessaire » (et non « suffisant ») ; ta phrase doit garder cette nuance.
3. **Déduction présentée comme un fait** : ce que tu déduis s'écrit sans renvoi, comme une
   déduction, ou avec `TODO(vérifier)`.
4. **Doute caché** : un doute du journal sur une phrase de la leçon doit être dans la leçon
   (`TODO(vérifier)`). Un libellé vérifié pour une version (Windows 10) ne vaut pas pour une
   autre (Windows 11) sans preuve.
5. **Cas sans verdict** : pour chaque situation que la leçon envisage, la lectrice doit savoir
   quoi conclure et quoi faire (prête, pas prête, quelle leçon suivre). Aucune situation laissée
   sans réponse.
6. **Risque pour l'apprenant** : perte de fichiers, de licence, d'argent ou de forfait. Dis
   l'ordre sûr (sauvegarder d'abord, vérifier que la copie s'ouvre, puis seulement supprimer),
   et annonce chaque téléchargement avec sa taille, avec une connexion qui n'utilise pas son
   forfait.
7. **Jargon non défini** : chaque terme est défini **avant ou à** sa première apparition, pas
   après.
8. **Longueur** : 1 200 à 2 000 mots (le pilote mesure, et c'est bloquant). Au premier jet, vise
   1 700 à 1 800 mots : les relecteurs demandent souvent des ajouts, et cette marge évite de
   couper ailleurs à chaque correction. Trop court : le
   mécanisme n'est pas expliqué, ou il manque un exemple réaliste. Trop long : la notion traite
   deux sujets ; écris au journal qu'il faut la couper. Ne compresse jamais en style
   télégraphique.
9. **Leçon mince** : des faits alignés sans le « pourquoi », un seul exemple trivial, une
   solution sans raisonnement. Awa doit pouvoir réexpliquer le mécanisme avec ses mots.

Défauts relevés sur les cinq leçons de novembre 2026 (relectures 2) :

10. **Phrase plus forte que la source** : « jamais », « toujours », « bloque », « garantit »,
    « le seul » quand la citation dit « peut », « souvent », « combat », « tend à ». Compare
    chaque verbe à la citation, mot pour mot.
11. **Sortie inventée ou retouchée** : toute sortie de code ou de commande est relevée en vrai,
    le jour même, et datée (« sortie relevée le … »). Une sortie coupée s'annonce comme un
    extrait (`…`). Jamais de date ni de version recopiée d'une ancienne leçon.
12. **Python pas encore enseigné** : chaque construction nouvelle pour le niveau (paire découpée
    par `for a, b in …`, fonction passée en paramètre, `next`, `any`, `setdefault`, compréhension,
    `encode`) est expliquée en une ou deux phrases sous le code.
13. **Commande qui ne marche pas chez Awa** : elle travaille dans Ubuntu (WSL) sous Windows 10.
    Prévois `python3` si `python` manque, l'arrêt d'un programme (`Ctrl+C`, trace
    `KeyboardInterrupt` normale), le deuxième terminal, et ce qui diffère sous Windows natif.
14. **Schéma et texte désaccordés** : mêmes numéros d'étapes, mêmes noms, mêmes regroupements ;
    chaque symbole ou couleur du schéma a sa légende.
15. **Exemple dont la conclusion ne sort pas de la sortie** : le commentaire d'un exemple ne dit
    que ce que la sortie montre vraiment. Un cas de sécurité « réglé » doit l'être pour de bon
    (cherche le canal restant : page affichée, journaux, réponse).
16. **Mot à double sens** : un même mot pour deux choses (« agent » humain et programme,
    « méthode » HTTP et Python, « paramètre » de modèle et de fonction) : change l'un des deux
    ou dis la différence.
17. **Glossaire** : chaque terme en gras est dans `docs/glossaire.md`, avec la même catégorie
    (A : anglais d'abord ; B : français puis anglais entre parenthèses). Sinon, ajoute l'entrée
    en même temps que la leçon.
18. **Mini-exercice ambigu** : relis chaque cas en cherchant une deuxième réponse défendable ;
    s'il y en a une, ajoute la précision qui la ferme. Au moins un mini-exercice fait écrire
    ou modifier du code quand la leçon en contient.

Défauts relevés sur les chapitres 7 à 9 du module 0.2 (décembre 2026) :

19. **Doc de la dernière version** : les pages générales d'un outil décrivent sa dernière
    version. Cite la page de la version de l'apprenante (par exemple `/docs/<cmd>/2.53.0` pour
    Git), ou la plus proche, et dis laquelle.
20. **Bloc à taper qui agit chez Awa avec les données d'un personnage** : un bloc qui vise le
    dépôt, l'adresse ou le compte du fil rouge se lit sans le taper, et la leçon le dit. Sinon,
    il agit sur les fichiers d'Awa. Si elle l'a tapé quand même, dis comment revenir en arrière.
21. **Valeur propre au relevé** : un hash, une empreinte, un numéro de processus ou une date
    seront différents chez Awa. Dis-le près du bloc, et ne lui fais jamais taper ces valeurs.
22. **Avertissement sans issue** : chaque « sinon, ça échouera » de la leçon a sa sortie relevée
    et la façon de s'en sortir. Vérifie aussi que la recette générale (« push refusé : pull,
    puis push ») marche dans les cas que la leçon crée elle-même ; sinon, donne la variante.
23. **Action dans une interface sans chemin** : pour chaque clic, dis où se trouve le bouton
    (menu, onglet, sous quel titre), d'après la doc. Si aucune page lue ne le dit, ne décris pas
    l'aspect : donne le libellé exact.
24. **Chaîne longue dans une phrase** : une empreinte, un hash complet ou une longue URL en code
    dans une phrase fait défiler l'écran du téléphone. Mets-la dans un bloc `text`.

Défauts relevés sur le chapitre 10 du module 0.2 (décembre 2026) :

25. **Version « corrigée » qui ne l'est pas** : avant de présenter une version comme saine, lis
    les avis de sécurité publiés après elle.
26. **Scénario impossible dans l'ordre des gestes** : rejoue la suite des étapes. Au chapitre 10,
    la leçon annonçait une croix rouge alors qu'aucun push ne séparait l'erreur de sa correction.
27. **Leçons voisines qui se contredisent** : quand deux leçons touchent au même fichier, au même
    dépôt ou au même réglage, les règles communes disent qui le crée, qui le modifie et ce qu'il
    contient à la fin de chaque leçon. « S'ajoute à » et « remplace » ne se confondent pas.
28. **Comportement en ligne non essayé** : ce qui n'a pas été vérifié sur le vrai service vient
    d'une page lue, et le journal dit que rien n'a été essayé.

Défauts relevés sur le chapitre 1 du module 0.3 (décembre 2026) :

29. **Préparation recopiée dans chaque leçon** : créer le dossier, activer le `.venv` et parer aux
    pannes tient en un bloc court, identique partout (fixé dans les règles communes). Dis si un
    fichier redonné est le même qu'avant, ou quelle ligne change.
30. **Conclusion que la sortie ne montre pas** : relis la ligne citée. `collected 2 items` montre
    ce qui est relancé, pas ce qui est réparé.
31. **Commande longue dans une phrase** : un node id entier déborde sur un téléphone. Même règle
    que le défaut 24 : bloc `bash`.
32. **Ajout sans adresse** : « ajoute un test » dit toujours dans quel fichier, à quel endroit, et
    donne la fonction entière. Un commentaire MDX ne se voit pas à l'écran.
33. **« Le premier », « le second »** : l'ordre des fichiers et l'ordre des sorties diffèrent souvent.
    Nomme la fonction ou le fichier.
34. **Règle posée, puis non suivie** : relis chaque exemple avec la règle que tu viens d'écrire
    (« choisis le cas le plus simple », « écris juste assez de code »).
35. **Une seule version de Python essayée** : l'apprenant sous Ubuntu 24.04 a Python 3.12. Rejoue
    chaque sortie avec 3.12 et signale les différences (repères `^`, messages, arrêts de pdb).
36. **Source d'un autre langage** : si la page parle de TypeScript ou de Java, dis-le dans la note
    de source, pas dans la phrase du cours.
37. **Réglage nommé, jamais montré** : pour un réglage de VS Code, donne la ligne exacte à écrire
    et l'endroit, virgule comprise.
38. **Durée relevée sur un PC chargé ou chaud** : note la charge et la vitesse du processeur avec
    chaque mesure, garde la plus petite, et n'écris une conclusion que si elle tient aussi sur un
    PC lent. Dis quoi faire quand le but chiffré est manqué.
39. **Un but chiffré, deux sens** : si une leçon reprend le but d'une autre, vérifie que c'est la
    même mesure. Sinon, écris « la même durée », pas « le même but ».
40. **« Changer une seule chose » non respecté** : quand la leçon pose cette règle, chaque étape de
    son exemple n'en change qu'une.
41. **Sortie annoncée, jamais montrée** : après un code à remplacer, donne la ligne que l'apprenant
    doit lire.

## Table des affirmations (obligatoire dans le journal)

Dans la partie « Rédaction » de `journal.md`, ajoute une table : chaque phrase de la leçon qui
affirme un fait vérifiable, avec l'identifiant du fait qui la prouve (`f12`), ou la mention
« règle de la formation ». Le renvoi `[^id]` de la phrase doit être la source de ce fait. Une
phrase sans fait ni règle doit être retirée, ou porter un `TODO(vérifier)`. Une règle de la
formation n'a pas de renvoi.

```markdown
| Phrase (début) | Fait ou règle |
| --- | --- |
| « Sous Windows, ouvre Paramètres avec… » | f27 |
| « Il faut 40 Go libres… » | règle de la formation |
```

## Après toi

Le pilote contrôle la leçon (format, MDX, rédaction, code exécuté, sources, copie) et analyse
ta trace. Ajoute la partie « Rédaction » à `journal.md` : tes décisions (structure, exemple,
analogie), ce que tu as écarté, tes doutes.
