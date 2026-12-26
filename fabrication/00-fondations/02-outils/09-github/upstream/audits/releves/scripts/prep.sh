. "$(dirname "$0")/env.sh"
echo "### PREP"
mkdir -p $HOME $GH/koffi-kara-exemple $GH/aicha-kara-exemple $S/pc-koffi
git init -q --bare -b main $KOFFI_DIR
cd $S/pc-koffi
git clone -q $KOFFI_URL site-karite 2>&1; cd site-karite; koffi
echo "# Coopérative de karité de Kara" > README.md
echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md
git add README.md catalogue.md; git commit -q -m "Site de la coopérative de Kara"
git push -q origin main 2>&1
# Le fork d'Aïcha sur GitHub
git clone -q --bare $KOFFI_DIR $AICHA_DIR
# Aïcha clone son fork
cd ~; git clone -q $AICHA_URL site-karite; cd site-karite; aicha
# Koffi avance
cd $S/pc-koffi/site-karite
echo "Marché de Kara : samedi, de 7 h à 13 h" > horaires.md
git add horaires.md; git commit -q -m "Horaires du marché"
echo "Savon au karité : 800 FCFA" >> catalogue.md
git add catalogue.md; git commit -q -m "Ajout du savon au catalogue"
git push -q origin main 2>&1
git log --oneline
