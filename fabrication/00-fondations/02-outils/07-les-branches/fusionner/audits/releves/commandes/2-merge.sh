cd ~/kara-fusionner
git switch -c prix-2027
echo "Savon au karité : 800 FCFA" >> catalogue.md
git add catalogue.md
git commit -m "Ajout du savon au catalogue"
git switch main
echo "Site réalisé par Koffi et Aïcha" >> README.md
git add README.md
git commit -m "Ajout des auteurs au README"
git log --oneline --graph --all
git merge prix-2027 -m "Fusion de la branche prix-2027"
git log --oneline --graph
git show --no-patch HEAD
git branch -d prix-2027
