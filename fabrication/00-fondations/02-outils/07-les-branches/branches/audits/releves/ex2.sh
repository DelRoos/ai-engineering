echo "Pot de 250 g : 1 500 FCFA" > commandes.md
git add commandes.md
git commit -m "Ajout de la page commandes"
echo "Livraison à Lomé le samedi" >> commandes.md
git add commandes.md
git commit -m "Ajout du jour de livraison"
git log --oneline --decorate --all --graph
git switch main
ls
echo "Beurre raffiné : 3 000 FCFA/kg" >> catalogue.md
git add catalogue.md
git commit -m "Ajout du beurre raffiné au catalogue"
git log --oneline --decorate --all --graph
