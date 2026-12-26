cd ~/kara-fusionner
git switch -c page-horaires
echo "Ouvert du lundi au samedi" > horaires.md
git add horaires.md
git commit -m "Ajout des horaires"
git merge main
git switch main
git log --oneline -3
