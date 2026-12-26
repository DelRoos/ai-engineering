cd ~
mkdir kara-branches
cd kara-branches
git init -b main
echo "# Coopérative de karité de Kara" > README.md
git add README.md
git commit -m "Initialisation du site de Kara"
echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md
git add catalogue.md
git commit -m "Ajout du catalogue de beurre de karité"
