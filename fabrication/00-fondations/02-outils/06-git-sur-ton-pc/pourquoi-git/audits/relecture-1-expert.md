# Relecture expert — `0.2/pourquoi-git`

## Défauts trouvés

- [majeur] `lecon.mdx:31,43,47` — Trois termes techniques nouveaux introduits dans la leçon et listés dans `<Vocabulaire>` (`DVCS`, `instantané`, `somme de contrôle`) sont absents du glossaire officiel, et `**centralisés**` (ligne 27) est mis en gras sans y figurer non plus — Preuve : `audits/tableau-faits.md:96-102`, `plan.yaml:47-53` et `ai-engineer/docs/glossaire.md` (aucune entrée pour `DVCS`, `instantané`, `somme de contrôle`, `centralisés`) ; `docs/glossaire.md` § « Contribuer au glossaire » impose d'ajouter chaque nouveau terme en même temps que le cours — Ajouter `DVCS` (catégorie A), `instantané` (catégorie B) et `somme de contrôle` (catégorie B) dans `ai-engineer/docs/glossaire.md` (section `Outils du développeur`, module `0.2`), et retirer le gras sur `**centralisés**` à la ligne 27 (s'il n'est pas retenu comme entrée du glossaire).

- [majeur] `lecon.mdx:169` — Titre de niveau 4 (`#### À retenir`) utilisé à l'intérieur d'un composant `<Notion>`, alors que la règle limite la profondeur aux titres de niveau 3 — Preuve : `docs/format-contenu.md:75` (« Les `<Notion>` produisent les titres de niveau 2. À l'intérieur d'une notion, utilise `###` au plus. ») — Remplacer `#### À retenir` par `### À retenir` (ou convertir en `<Resume>` lors de l'assemblage du chapitre).

- [majeur] `assets/pourquoi-git-schema.svg:23,25,37,40,44,53` — Risque de débordement de texte hors des boîtes et du `viewBox` (`width="560"`) — Preuve : avec `font-size="18"` en `system-ui, sans-serif`, `"Dépôt + historique (.git)"` (25 caractères, ~235 px) dépasse les rectangles `width="210"` (lignes 44 et 53) ; `"lien → index v1"` (15 caractères, ~142 px) et `"import.py (v1)"` (14 caractères, ~133 px) dépassent ou touchent les bords de leurs rectangles (`width="136"` et `width="130"`, lignes 23 et 37) ; le titre `"2. Modèle distribué (chaque PC a tout l'historique)"` (51 caractères à `font-size="21"`, ligne 40) frôle les 560 px du `viewBox` — Élargir le `viewBox` (par exemple à `640` ou `680` de large) ou réduire la taille de police (`font-size="15"` ou `"16"` dans les boîtes, `"19"` pour les titres de section) et vérifier le rendu visuel.

- [mineur] `lecon.mdx:15` — La phrase attribuée à `[^progit-1-1]` mentionne « un court message descriptif », qui n'apparaît pas dans la citation source — Preuve : `sources.yaml:24` (`f1`) et `pages/e89da9c9f763dea4.txt:446` évoquent les changements, l'auteur et la date (« qui a modifié quelque chose... et quand »), mais pas le message descriptif — Retirer « et un court message descriptif » de cette phrase (cette notion est déjà montrée dans l'Exemple 1) ou scinder la phrase sans renvoi sur ce point.

- [mineur] `lecon.mdx:149` — Simple emphase en gras (`**un seul**`) qui déclenche inutilement le détecteur de termes hors glossaire (à distinguer des vrais termes techniques et des débuts de puces en gras aux lignes 19-21 et 35-37) — Preuve : `audits/tableau-faits.md:102` signale `un seul` comme terme en gras absent du glossaire — Retirer le gras autour de `un seul` à la ligne 149.

- [mineur] `lecon.mdx:35,53,55,127,164,172,173,174` — Huit phrases dépassent la limite de 20 mots (`AGENTS.md` § 5), en particulier la ligne 55 (32 mots) et la ligne 174 (26 mots) — Preuve : mesure directe sur `lecon.mdx` (L35 : 21 mots, L53 : 22 mots, L55 : 32 mots, L127 : 23 mots, L164 : 22 mots, L172 : 21 mots, L173 : 22 mots, L174 : 26 mots) — Scinder au moins les phrases des lignes 55 et 174 en deux phrases courtes.

## Note sur les termes hors glossaire

Parmi les éléments détectés par `tableau_faits.py` ou mis en gras dans la leçon :
- **Vrais nouveaux termes techniques à ajouter à `docs/glossaire.md`** : `DVCS` (cat. A), `instantané` (cat. B), `somme de contrôle` (cat. B).
- **Mises en gras non terminologiques** : les têtes de puces (`Un historique horodaté`, `Un retour arrière sûr`, `Le travail en parallèle`, `Travail hors connexion`, `Vitesse`, `Sécurité`) et l'emphase `un seul` (ligne 149) ne sont pas des termes à ajouter au glossaire. `centralisés` (ligne 27) n'est pas repris dans `<Vocabulaire>` ni dans `plan.yaml` : il vaut mieux lui retirer le gras.

## Faits non vérifiés

- Les empreintes SHA-1 et timestamps exacts des sorties Git (`lecon.mdx:88-89`, `109-111`), qui dépendent de l'horodatage exact du 23 décembre 2026 à 21:58:45 +0100. Les commandes `bash` des deux exemples ont toutefois été exécutées avec Git Bash et produisent exactement la structure de sortie attendue.
- Le rendu visuel réel de `assets/pourquoi-git-schema.svg` dans Chrome / Next.js (`visuel.py` non exécuté).
