// Copie les images des modules (dossier assets/ à côté de fiche.md) dans public/assets/<id du module>/,
// pour que le site les serve. Lancé avant `next dev` et `next build` (scripts predev et prebuild).
// Le cours appelle une image par ./assets/nom.svg ; content.ts réécrit ce chemin en /assets/<id>/nom.svg.
import fs from "node:fs";
import path from "node:path";

const PLATEFORME = process.cwd();
const RACINE = path.resolve(PLATEFORME, "..");
const CIBLE = path.join(PLATEFORME, "public", "assets");
const ETAPES = ["00-fondations", "01-ml", "02-deep-learning", "03-llm", "04-production", "05-securite", "06-capstone"];
const EXTENSIONS = new Set([".svg", ".png", ".webp"]);

function dossiers(racine) {
  if (!fs.existsSync(racine)) return [];
  return fs
    .readdirSync(racine, { withFileTypes: true })
    .filter((d) => d.isDirectory())
    .map((d) => path.join(racine, d.name));
}

function idDuModule(dossier) {
  const fiche = path.join(dossier, "fiche.md");
  if (!fs.existsSync(fiche)) return null;
  const m = fs.readFileSync(fiche, "utf8").match(/^id:\s*"?([^"\r\n]+)"?\s*$/m);
  return m ? m[1].trim() : null;
}

fs.rmSync(CIBLE, { recursive: true, force: true });
let copiees = 0;
const modules = [...ETAPES.flatMap((e) => dossiers(path.join(RACINE, e))), ...dossiers(path.join(PLATEFORME, "demo"))];
for (const dossier of modules) {
  const assets = path.join(dossier, "assets");
  const id = idDuModule(dossier);
  if (!id || !fs.existsSync(assets)) continue;
  const destination = path.join(CIBLE, id);
  fs.mkdirSync(destination, { recursive: true });
  for (const f of fs.readdirSync(assets)) {
    if (!EXTENSIONS.has(path.extname(f).toLowerCase())) continue;
    fs.copyFileSync(path.join(assets, f), path.join(destination, f));
    copiees += 1;
  }
}
console.log(`assets : ${copiees} image(s) copiée(s) dans public/assets/`);
