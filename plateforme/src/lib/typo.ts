/**
 * Typographie française : espace insécable (U+00A0) avant « : ; ! ? » et « » », et après « « ».
 * Le dépôt garde des espaces simples, plus faciles à taper ; la plateforme les remplace à
 * l'affichage, pour qu'un signe ne passe jamais seul en début de ligne sur un téléphone.
 */
export function typo(text: string): string {
  return text.replace(/ ([:;!?»])/g, "\u00a0$1").replace(/« /g, "«\u00a0");
}

/** Nœud minimal de l'arbre Markdown (mdast) : seuls les champs lus ici. */
type Node = {
  type: string;
  value?: unknown;
  children?: Node[];
  attributes?: { type: string; name?: string; value?: unknown }[];
};

/** Attributs de composants MDX affichés comme texte (titres des notions, exemples, erreurs…). */
const TEXT_ATTRIBUTES = new Set(["titre", "label"]);

/**
 * Plugin remark : applique `typo` au texte du cours et aux titres des composants.
 * Le code (blocs, `code en ligne`) et les formules ne sont pas des nœuds « text » :
 * ils ne sont jamais modifiés.
 */
export function remarkTypo() {
  const walk = (node: Node) => {
    if (node.type === "text" && typeof node.value === "string") {
      node.value = typo(node.value);
    }
    for (const attr of node.attributes ?? []) {
      if (attr.type === "mdxJsxAttribute" && TEXT_ATTRIBUTES.has(attr.name ?? "") && typeof attr.value === "string") {
        attr.value = typo(attr.value);
      }
    }
    node.children?.forEach(walk);
  };
  return (tree: Node) => walk(tree);
}
