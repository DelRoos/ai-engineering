# Fin de l'erreur 1 : résolution du conflit, comme dans la leçon « Résoudre un conflit ».
source "$(dirname "$0")/env.sh"
export GHROOT=$D/github-err1
export HOME=$D/err1; cd ~/site-karite
echo "=== ERR1-fin"
r cat points-de-vente.md
printf '# Points de vente\n\n- Marché de Kara : le samedi, de 6 h à 13 h\n- Boutique de Lomé : du lundi au vendredi, de 8 h à 17 h\n' > points-de-vente.md
echo '$ (contenu final écrit dans l éditeur, sans marqueurs)'
r git diff --check
r git add points-de-vente.md
r GIT_EDITOR=true git commit
r git push
r git log --oneline --graph -5
