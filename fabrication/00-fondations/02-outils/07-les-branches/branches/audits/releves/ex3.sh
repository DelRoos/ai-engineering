git branch brouillon
git branch -d brouillon
git switch -c essai-coleurs
echo "Couleur principale : vert karité" > style.md
git add style.md
git commit -m "Essai d'une couleur verte"
git branch -m essai-couleurs
git switch main
git log --oneline main..essai-couleurs
git branch -d essai-couleurs
git branch -D essai-couleurs
git branch
