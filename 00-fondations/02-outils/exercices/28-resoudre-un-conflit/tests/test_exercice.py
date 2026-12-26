"""Tests de l'exercice « Résoudre un conflit de fusion »."""

import shutil
import subprocess

import pytest
from exercice import abort_merge, finish_merge, merge_and_list_conflicts, resolve_file

# Valeurs des tests (différentes de celles de l'énoncé).
CATALOGUE_DEPART = (
    "# Catalogue de Kara\n"
    "\n"
    "Huile de karité : 3 000 FCFA le litre\n"
    "\n"
    "Savon noir : 600 FCFA le pain\n"
)
CATALOGUE_AICHA = CATALOGUE_DEPART.replace("3 000 FCFA le litre", "3 200 FCFA le litre")
CATALOGUE_KOFFI = CATALOGUE_DEPART.replace(
    "3 000 FCFA le litre", "3 000 FCFA la bouteille de 1 litre"
)
CATALOGUE_FINAL = CATALOGUE_DEPART.replace(
    "3 000 FCFA le litre", "3 200 FCFA la bouteille de 1 litre"
)
ACCUEIL_DEPART = "# Bienvenue\n\nOuvert du lundi au vendredi.\n"
ACCUEIL_AICHA = ACCUEIL_DEPART.replace("vendredi", "jeudi")
ACCUEIL_KOFFI = ACCUEIL_DEPART.replace("vendredi", "samedi")
CONTACT_DEPART = "Coopérative de karité, Kara\n"
CONTACT_KOFFI = CONTACT_DEPART + "Marché : chaque mercredi\n"
UNMERGED_CODES = {"UU", "AA", "DD", "AU", "UA", "DU", "UD"}

# Les trois branches de Koffi, toutes parties du commit de départ :
# - « marche-mercredi » ne touche que contact.md : la fusion passe sans conflit ;
# - « huile-bouteille » touche contact.md et catalogue.md : un conflit ;
# - « grand-changement » touche les trois fichiers : deux conflits.
BRANCHES = {
    "marche-mercredi": {"contact.md": CONTACT_KOFFI},
    "huile-bouteille": {"contact.md": CONTACT_KOFFI, "catalogue.md": CATALOGUE_KOFFI},
    "grand-changement": {
        "contact.md": CONTACT_KOFFI,
        "catalogue.md": CATALOGUE_KOFFI,
        "accueil.md": ACCUEIL_KOFFI,
    },
}
GIT_ENV_VARS = {
    "GIT_CONFIG_NOSYSTEM": "1",
    "GIT_PAGER": "cat",
    "GIT_EDITOR": "true",
    "LANG": "C",
    "LC_ALL": "C",
}


def _isolate(monkeypatch, folder):
    """Isole Git de la configuration de la machine : aucun éditeur, aucune saisie."""
    global_config = folder / "gitconfig-vide"
    global_config.write_text("", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(global_config))
    for name, value in GIT_ENV_VARS.items():
        monkeypatch.setenv(name, value)


@pytest.fixture(autouse=True)
def git_isole(tmp_path, monkeypatch):
    _isolate(monkeypatch, tmp_path)


def git(repo, *args):
    """Lance une commande Git de préparation ou de contrôle et renvoie sa sortie."""
    result = subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert result.returncode == 0, (
        f"Préparation du test : git {args} a échoué : {result.stderr}"
    )
    return result.stdout.strip()


def commit_files(repo, files, message):
    """Écrit les fichiers, les ajoute et fait un commit."""
    for name, text in files.items():
        (repo / name).write_text(text, encoding="utf-8")
    git(repo, "add", *files)
    git(repo, "commit", "-q", "-m", message)


@pytest.fixture(scope="session")
def model(tmp_path_factory):
    """Construit une seule fois le dépôt modèle ; chaque test en fait une copie.

    Renvoie (dossier, hashes des branches avant toute fusion).
    """
    folder = tmp_path_factory.mktemp("modele")
    repo = folder / "kara-site"
    repo.mkdir()
    with pytest.MonkeyPatch.context() as monkeypatch:
        _isolate(monkeypatch, folder)
        git(repo, "init", "-q", "-b", "main")
        # Identité locale au dépôt, écrite directement dans .git/config.
        with open(repo / ".git" / "config", "a", encoding="utf-8") as config:
            config.write("[user]\n\tname = Aïcha Diallo\n\temail = aicha@example.com\n")
        commit_files(
            repo,
            {
                "accueil.md": ACCUEIL_DEPART,
                "catalogue.md": CATALOGUE_DEPART,
                "contact.md": CONTACT_DEPART,
            },
            "Site de départ",
        )
        for branch, files in BRANCHES.items():
            git(repo, "switch", "-q", "-c", branch, "main")
            commit_files(repo, files, f"Travail de Koffi sur {branch}")
        git(repo, "switch", "-q", "main")
        commit_files(
            repo,
            {"catalogue.md": CATALOGUE_AICHA, "accueil.md": ACCUEIL_AICHA},
            "Nouveau prix de l'huile",
        )
        names = ["main", *BRANCHES]
        hashes = dict(zip(names, git(repo, "rev-parse", *names).split()))
    return repo, hashes


@pytest.fixture
def repo(model, tmp_path):
    """Une copie neuve du dépôt modèle, sur main, sans fusion en cours."""
    source, _ = model
    copy = tmp_path / "kara-site"
    shutil.copytree(source, copy)
    return copy


@pytest.fixture
def hashes(model):
    return model[1]


def unmerged(repo):
    """Liste triée des fichiers en conflit, d'après git status -s."""
    lines = git(repo, "status", "-s").splitlines()
    return sorted(line[3:] for line in lines if line[:2] in UNMERGED_CODES)


def merge_head_exists(repo):
    return (repo / ".git" / "MERGE_HEAD").is_file()


def read(repo, name):
    return (repo / name).read_text(encoding="utf-8")


# --- merge_and_list_conflicts -------------------------------------------------


def test_fusion_sans_conflit_renvoie_une_liste_vide_et_fusionne(repo, hashes):
    result = merge_and_list_conflicts(repo, "marche-mercredi")
    assert result == [], (
        f"Sans conflit, la fonction doit renvoyer [] ; obtenu : {result!r}."
    )
    parents = git(repo, "log", "-1", "--format=%P", "main").split()
    assert parents == [hashes["main"], hashes["marche-mercredi"]], (
        "La fusion doit être faite dans main : le dernier commit de main doit avoir deux parents, "
        f"l'ancien main puis la branche de Koffi. Parents obtenus : {parents}. "
        "Piste : as-tu lancé git merge depuis main, sans changer de branche ?"
    )
    assert read(repo, "contact.md") == CONTACT_KOFFI, (
        "Après la fusion, contact.md doit contenir le jour de marché ajouté par Koffi."
    )


def test_conflit_renvoie_le_fichier_en_conflit(repo, hashes):
    result = merge_and_list_conflicts(repo, "huile-bouteille")
    assert result == ["catalogue.md"], (
        f"Attendu : ['catalogue.md'] (seul fichier en conflit) ; obtenu : {result!r}. "
        "Piste : contact.md a été fusionné sans problème, il ne doit pas être dans la liste."
    )
    assert merge_head_exists(repo), (
        "La fusion doit rester en pause (fichier .git/MERGE_HEAD présent). "
        "Piste : n'abandonne pas la fusion et ne fais pas de commit dans cette fonction."
    )
    head, branch = git(repo, "rev-parse", "HEAD", "huile-bouteille").split()
    assert head == hashes["main"], (
        "Pendant le conflit, main ne doit pas avancer : aucun commit n'est encore créé."
    )
    assert branch == hashes["huile-bouteille"], (
        "La branche de Koffi ne doit pas bouger. Piste : as-tu fusionné dans le mauvais sens ?"
    )
    text = read(repo, "catalogue.md")
    assert "<<<<<<< HEAD" in text and ">>>>>>> huile-bouteille" in text, (
        f"catalogue.md doit contenir les marqueurs écrits par Git. Contenu obtenu :\n{text}"
    )


def test_deux_conflits_sont_tous_listes_et_tries(repo):
    result = merge_and_list_conflicts(repo, "grand-changement")
    assert result == ["accueil.md", "catalogue.md"], (
        f"Attendu : ['accueil.md', 'catalogue.md'], triés ; obtenu : {result!r}. "
        "Piste : garde chaque ligne de git status -s qui commence par UU."
    )


def test_branche_inexistante_leve_value_error(repo, hashes):
    with pytest.raises(ValueError):
        merge_and_list_conflicts(repo, "huile-en-pot")
    assert git(repo, "rev-parse", "HEAD") == hashes["main"], (
        "Une branche inexistante ne doit rien changer à main."
    )
    assert not merge_head_exists(repo), "Aucune fusion ne doit être en cours."


# --- resolve_file -------------------------------------------------------------


def test_resolve_file_ecrit_le_texte_et_fait_git_add(repo):
    merge_and_list_conflicts(repo, "huile-bouteille")
    resolve_file(repo, "catalogue.md", CATALOGUE_FINAL)

    on_disk = read(repo, "catalogue.md")
    assert on_disk == CATALOGUE_FINAL, (
        f"Le fichier doit contenir exactement final_text.\nAttendu :\n{CATALOGUE_FINAL}\nObtenu :\n{on_disk}"
    )
    status = git(repo, "status", "-s")
    assert "UU catalogue.md" not in status, (
        f"catalogue.md doit être marqué comme résolu. git status -s affiche :\n{status}\n"
        "Piste : as-tu lancé git add sur le fichier ?"
    )
    staged = git(repo, "show", ":catalogue.md") + "\n"
    assert staged == CATALOGUE_FINAL, (
        "La staging area doit contenir le texte final, pas la version avec marqueurs. "
        f"Contenu ajouté :\n{staged}\nPiste : écris le fichier d'abord, puis lance git add."
    )


def test_resolve_file_refuse_un_marqueur_oublie(repo):
    merge_and_list_conflicts(repo, "huile-bouteille")
    for marker_line in [">>>>>>> huile-bouteille", "=======", "<<<<<<< HEAD"]:
        # Le marqueur est au milieu du texte, pas sur la première ligne.
        bad_text = CATALOGUE_FINAL.replace(
            "\nSavon noir", f"\n{marker_line}\nSavon noir"
        )
        with pytest.raises(ValueError):
            resolve_file(repo, "catalogue.md", bad_text)
        assert unmerged(repo) == ["catalogue.md"], (
            f"Avec la ligne {marker_line!r} encore là, catalogue.md doit rester en conflit. "
            "Piste : vérifie chaque ligne du texte avant d'écrire et avant git add."
        )


def test_resolve_file_refuse_un_fichier_hors_conflit(repo):
    merge_and_list_conflicts(repo, "huile-bouteille")
    with pytest.raises(ValueError):
        resolve_file(repo, "contact.md", "Texte écrasé\n")
    assert read(repo, "contact.md") == CONTACT_KOFFI, (
        "contact.md n'était pas en conflit : la fonction ne doit pas le modifier."
    )
    with pytest.raises(ValueError):
        resolve_file(repo, "tarifs.md", "Fichier qui n'existe pas\n")
    assert not (repo / "tarifs.md").exists(), (
        "Un fichier hors conflit ne doit pas être créé."
    )


# --- finish_merge -------------------------------------------------------------


def test_finish_merge_cree_un_commit_de_fusion_a_deux_parents(repo, hashes):
    merge_and_list_conflicts(repo, "huile-bouteille")
    resolve_file(repo, "catalogue.md", CATALOGUE_FINAL)
    message = "Fusion de huile-bouteille : 3 200 FCFA la bouteille"
    result = finish_merge(repo, message)

    head, parents, subject = git(repo, "log", "-1", "--format=%H%n%P%n%s").splitlines()
    assert result == head, (
        f"Attendu : le hash complet du nouveau commit ({head}) ; obtenu : {result!r}."
    )
    assert parents.split() == [hashes["main"], hashes["huile-bouteille"]], (
        "Le merge commit doit avoir deux parents : l'ancien main puis la branche de Koffi. "
        f"Parents obtenus : {parents}. Piste : ne supprime pas la fusion en cours avant le commit."
    )
    assert subject == message, f"Message attendu : {message!r} ; obtenu : {subject!r}."
    assert git(repo, "status", "-s") == "", (
        "Après la fusion, le dépôt doit être propre : tout est dans le merge commit."
    )
    assert not merge_head_exists(repo), "Après le commit, la fusion doit être terminée."


def test_finish_merge_refuse_s_il_reste_un_conflit(repo, hashes):
    merge_and_list_conflicts(repo, "grand-changement")
    resolve_file(repo, "catalogue.md", CATALOGUE_FINAL)
    with pytest.raises(ValueError):
        finish_merge(repo, "Fusion trop tôt")
    assert git(repo, "rev-parse", "HEAD") == hashes["main"], (
        "accueil.md est encore en conflit : aucun commit ne doit être créé."
    )
    assert unmerged(repo) == ["accueil.md"], (
        f"accueil.md doit rester en conflit ; fichiers en conflit obtenus : {unmerged(repo)}. "
        "Piste : finish_merge ne doit pas faire git add à ta place."
    )
    assert merge_head_exists(repo), "La fusion doit rester en pause."


def test_finish_merge_refuse_sans_fusion_en_cours(repo, hashes):
    (repo / "catalogue.md").write_text(CATALOGUE_FINAL, encoding="utf-8")
    git(repo, "add", "catalogue.md")
    with pytest.raises(ValueError):
        finish_merge(repo, "Pas une fusion")
    assert git(repo, "rev-parse", "HEAD") == hashes["main"], (
        "Sans fusion en cours, finish_merge ne doit créer aucun commit."
    )


def test_finish_merge_refuse_un_message_vide(repo, hashes):
    merge_and_list_conflicts(repo, "huile-bouteille")
    resolve_file(repo, "catalogue.md", CATALOGUE_FINAL)
    with pytest.raises(ValueError):
        finish_merge(repo, "")
    assert git(repo, "rev-parse", "HEAD") == hashes["main"], (
        "Avec un message vide, git commit échoue : aucun commit ne doit être créé."
    )
    assert merge_head_exists(repo), (
        "Le commit a échoué : la fusion doit rester en pause, pour que tu puisses réessayer. "
        "Piste : regarde le returncode de git commit et lève ValueError s'il ne vaut pas 0."
    )

# --- abort_merge --------------------------------------------------------------


def test_abort_merge_remet_main_dans_l_etat_d_avant(repo, hashes):
    merge_and_list_conflicts(repo, "grand-changement")
    resolve_file(repo, "catalogue.md", CATALOGUE_FINAL)
    abort_merge(repo)

    head = git(repo, "rev-parse", "HEAD")
    assert head == hashes["main"], (
        f"main doit revenir sur son ancien commit {hashes['main']} ; obtenu : {head}. "
        "Piste : git merge --abort ne crée aucun commit."
    )
    assert not merge_head_exists(repo), (
        "Après l'abandon, aucune fusion ne doit être en cours."
    )
    status = git(repo, "status", "-s")
    assert status == "", (
        f"Le dépôt doit être propre ; git status -s affiche :\n{status}"
    )
    expected = {
        "catalogue.md": CATALOGUE_AICHA,
        "accueil.md": ACCUEIL_AICHA,
        "contact.md": CONTACT_DEPART,
    }
    for name, text in expected.items():
        assert read(repo, name) == text, (
            f"{name} doit retrouver sa version d'avant la fusion.\nAttendu :\n{text}\nObtenu :\n{read(repo, name)}"
        )


def test_abort_merge_refuse_sans_fusion_en_cours(repo, hashes):
    with pytest.raises(ValueError):
        abort_merge(repo)
    assert git(repo, "rev-parse", "HEAD") == hashes["main"], "main ne doit pas bouger."
