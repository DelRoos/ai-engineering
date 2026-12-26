cd ~
mkdir kara-mini2
cd kara-mini2
git init -q -b main
echo "# Coopérative de karité de Kara" > README.md
git add README.md
git commit -q -m "Initialisation du site de Kara"
git switch -q -c page-horaires
echo "Ouvert du lundi au samedi" > horaires.md
git add horaires.md
git commit -q -m "Ajout des horaires"
git switch main
git merge --no-ff page-horaires -m "Fusion de la branche page-horaires"
git log --oneline --graph
git branch -d page-horaires
