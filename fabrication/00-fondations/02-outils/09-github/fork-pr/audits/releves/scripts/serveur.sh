# Prépare le « GitHub » local (non montré) : dépôt de Koffi (historique résumé de la leçon 9.3),
# l'ancien clone d'Aïcha (~/site-karite, leçon 9.3), puis le fork d'Aïcha.
source "$(dirname "$0")/env.sh"
mkdir -p "$D/github/koffi-kara-exemple" "$D/github/aicha-kara-exemple" "$HOME" "$D/koffi-pc"
git init -q --bare -b main "$D/github/koffi-kara-exemple/site-karite.git"
cd "$D/koffi-pc" && git init -q -b main kara-github && cd kara-github && koffi
echo "# Coopérative de karité de Kara" > README.md
echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md
git add README.md catalogue.md && git commit -q -m "Site de la coopérative de Kara"
echo "Marché de Kara : samedi, de 7 h à 13 h" > horaires.md
git add horaires.md && git commit -q -m "Horaires du marché"
echo "Contact : cooperative-kara@example.com" > contact.md
git add contact.md && git commit -q -m "Page contact"
echo "Savon au karité : 800 FCFA" >> catalogue.md
git add catalogue.md && git commit -q -m "Ajout du savon au catalogue"
git remote add origin git@github.com:koffi-kara-exemple/site-karite.git
git push -q -u origin main 2>&1
cd "$HOME" && git clone -q git@github.com:koffi-kara-exemple/site-karite.git site-karite
# Le fork : copie du dépôt de Koffi dans le compte d'Aïcha, côté serveur.
git clone -q --bare "$D/github/koffi-kara-exemple/site-karite.git" "$D/github/aicha-kara-exemple/site-karite.git"
echo "serveur prêt"
