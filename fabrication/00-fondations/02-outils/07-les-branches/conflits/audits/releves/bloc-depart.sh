cd ~
mkdir kara-conflits
cd kara-conflits
git init -b main
echo "# Catalogue de la coopérative de Kara" > catalogue.md
echo "" >> catalogue.md
echo "Beurre de karité brut : 2 500 FCFA le kilo" >> catalogue.md
echo "Savon au karité : 500 FCFA le pain" >> catalogue.md
echo "Coopérative de karité, Kara (Togo)" > contact.md
git add catalogue.md contact.md
git commit -m "Catalogue et page contact"
git switch -c ajout-pot
sed -i "s/2 500 FCFA le kilo/2 500 FCFA le pot de 1 kg/" catalogue.md
echo "Horaires : du lundi au samedi, 8 h - 17 h" >> contact.md
git add catalogue.md contact.md
git commit -m "Vendre le beurre en pot de 1 kg, ajouter les horaires"
git switch main
sed -i "s/2 500 FCFA le kilo/2 750 FCFA le kilo/" catalogue.md
git add catalogue.md
git commit -m "Nouveau prix du beurre brut : 2 750 FCFA"
