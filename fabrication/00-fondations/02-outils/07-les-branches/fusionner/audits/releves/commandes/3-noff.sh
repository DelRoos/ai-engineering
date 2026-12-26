cd ~/kara-fusionner
git switch -c page-galerie
echo "# Galerie" > galerie.md
git add galerie.md
git commit -m "Ajout de la page galerie"
echo "Photo : atelier de Kara" >> galerie.md
git add galerie.md
git commit -m "Ajout d'une photo à la galerie"
git switch main
git merge --no-ff page-galerie -m "Fusion de la branche page-galerie"
git log --oneline --graph
git branch -d page-galerie
