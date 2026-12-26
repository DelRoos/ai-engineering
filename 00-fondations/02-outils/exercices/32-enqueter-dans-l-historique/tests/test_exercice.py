"""Tests de l'exercice « Enquêter dans l'historique : qui, quand, et ce qu'il y avait avant ».

La scène (un petit dépôt de six commits) est construite une seule fois, puis chaque test
en reçoit une copie neuve. Les tests vérifient des hash, des noms et des contenus,
jamais le texte des messages de Git.
"""

import os
import shutil
import subprocess

import pytest
from exercice import commits_touching_text, file_at_commit, who_wrote_line

KOFFI = "Koffi Mensah <koffi@example.com>"
AICHA = "Aïcha Diallo <aicha@example.com>"

TARIFS_V1 = (
    "# Tarifs de la coopérative de Kara\n"
    "- Savon noir : 700 FCFA\n"
    "- Beurre de karité : 2 000 FCFA/kg\n"
)
TARIFS_V2 = TARIFS_V1 + "- Huile de karité: 3 200 FCFA/litre\n"
TARIFS_V3 = TARIFS_V2.replace("karité: 3 200", "karité : 3 200")
TARIFS_V4 = TARIFS_V3.replace("700 FCFA", "750 FCFA")
LIVRAISON_V1 = "Livraison à Sokodé : 1 000 FCFA\n"
LIVRAISON_V2 = LIVRAISON_V1 + "Livraison à Kpalimé : 700 FCFA\n"


def _isolate(monkeypatch, folder):
    """Isole Git de la configuration de la machine : aucun éditeur, aucune saisie."""
    empty_config = folder / "gitconfig-vide"
    empty_config.write_text("", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty_config))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_PAGER", "cat")
    monkeypatch.setenv("GIT_EDITOR", "true")
    monkeypatch.setenv("LANG", "C")
    monkeypatch.setenv("LC_ALL", "C")
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        monkeypatch.delenv(name, raising=False)


@pytest.fixture(autouse=True)
def isolate_git(tmp_path, monkeypatch):
    _isolate(monkeypatch, tmp_path)


# ---------------------------------------------------------------------------
# Outils pour préparer le dépôt de test
# ---------------------------------------------------------------------------


def _git(repo, *args, env=None):
    """Lance une commande Git dans `repo` et renvoie sa sortie (erreur si Git échoue)."""
    result = subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
        env=env,
    )
    return result.stdout.strip()


def _commit(repo, files, message, author, date):
    """Écrit les fichiers {chemin: contenu}, puis fait un commit daté, au nom de `author`.

    Le committer reste l'identité du dépôt (Koffi) : l'auteur peut donc être différent.
    """
    for name, content in files.items():
        target = repo / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    _git(repo, "add", *files)
    stamp = f"{date}T10:00:00+00:00"
    env = {**os.environ, "GIT_AUTHOR_DATE": stamp, "GIT_COMMITTER_DATE": stamp}
    _git(repo, "commit", "-q", f"--author={author}", "-m", message, env=env)


def _build_scene(root):
    """Le site de la coopérative de Kara, du 1er au 18 décembre 2026.

    c1 Koffi : tarifs.md (titre, savon noir 700, beurre) et contact.md
    c2 Aïcha : ligne de l'huile (sans espace avant « : ») et pages/livraison.md (Sokodé)
    c3 Koffi : seulement une espace avant les deux-points de l'huile
    c4 Aïcha : savon noir 700 -> 750 FCFA (la ligne garde « Savon noir »)
    c5 Koffi : livraison à Kpalimé, 700 FCFA, dans pages/livraison.md
    c6 Aïcha : « 700 FCFA » seulement dans le message ; contact.md change
    """
    repo = root / "kara-enquete"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "--local", "user.name", "Koffi Mensah")
    _git(repo, "config", "--local", "user.email", "koffi@example.com")
    _commit(
        repo,
        {"tarifs.md": TARIFS_V1, "contact.md": "Kara, Togo\n"},
        "Créer la page des tarifs",
        KOFFI,
        "2026-12-01",
    )
    _commit(
        repo,
        {"tarifs.md": TARIFS_V2, "pages/livraison.md": LIVRAISON_V1},
        "Ajouter l'huile et la livraison",
        AICHA,
        "2026-12-04",
    )
    _commit(
        repo, {"tarifs.md": TARIFS_V3}, "Mettre une espace avant les deux-points", KOFFI, "2026-12-07"
    )
    _commit(repo, {"tarifs.md": TARIFS_V4}, "Savon noir à 750 FCFA", AICHA, "2026-12-10")
    _commit(
        repo, {"pages/livraison.md": LIVRAISON_V2}, "Livrer aussi à Kpalimé", KOFFI, "2026-12-14"
    )
    _commit(
        repo,
        {"contact.md": "Kara, Togo\nOuvert le samedi\n"},
        "Rappel : le savon noir coûtait 700 FCFA",
        AICHA,
        "2026-12-18",
    )
    # Un seul appel pour les six hash, du plus ancien au plus récent : c[1] à c[6].
    hashes = _git(repo, "rev-list", "--reverse", "HEAD").splitlines()
    return repo, dict(enumerate(hashes, start=1))


@pytest.fixture(scope="session")
def template(tmp_path_factory):
    """Construit la scène une seule fois : chaque test en reçoit une copie neuve.

    Une commande Git peut prendre un dixième de seconde sur certains PC :
    copier un dossier est bien plus rapide que de refaire tous les commits.
    """
    root = tmp_path_factory.mktemp("modele")
    with pytest.MonkeyPatch.context() as mp:
        _isolate(mp, root)
        return _build_scene(root)


@pytest.fixture
def scene(tmp_path, template):
    """Copie neuve du dépôt : (dossier du dépôt, {numéro: hash complet du commit})."""
    repo, commits = template
    return shutil.copytree(repo, tmp_path / repo.name), commits


def _status(repo):
    return _git(repo, "status", "--porcelain")


# ---------------------------------------------------------------------------
# who_wrote_line
# ---------------------------------------------------------------------------


def _check_blame(result, expected_commit, expected_author, expected_summary, what):
    assert isinstance(result, dict) and {"commit", "author", "summary"} <= set(result), (
        "who_wrote_line doit renvoyer un dictionnaire avec les clés 'commit', 'author' "
        f"et 'summary'. Tu as renvoyé : {result!r}"
    )
    assert result["commit"] == expected_commit, (
        f"{what} : 'commit' doit être le hash complet {expected_commit} (40 caractères), "
        f"tu as renvoyé {result['commit']!r}. Lis le premier mot de la sortie de "
        "git blame --porcelain, et vérifie que -L vise bien cette seule ligne."
    )
    assert result["author"] == expected_author, (
        f"{what} : 'author' doit valoir {expected_author!r}, tu as renvoyé "
        f"{result['author']!r}. Prends la ligne qui commence par « author » "
        "(pas « committer »), sans le mot author."
    )
    assert result["summary"] == expected_summary, (
        f"{what} : 'summary' doit être le titre du commit, {expected_summary!r}. "
        f"Tu as renvoyé {result['summary']!r}."
    )


def test_blame_ligne_changee_par_aicha(scene):
    repo, c = scene
    result = who_wrote_line(repo, "tarifs.md", 2)
    _check_blame(result, c[4], "Aïcha Diallo", "Savon noir à 750 FCFA", "Ligne 2 de tarifs.md")


def test_blame_ligne_du_premier_commit(scene):
    repo, c = scene
    result = who_wrote_line(repo, "tarifs.md", 3)
    _check_blame(result, c[1], "Koffi Mensah", "Créer la page des tarifs", "Ligne 3 de tarifs.md")
    assert not result["commit"].startswith("^"), (
        "Le ^ du premier commit ne fait pas partie du hash : avec --porcelain, Git donne le hash complet."
    )


def test_blame_premiere_ligne_du_fichier(scene):
    repo, c = scene
    result = who_wrote_line(repo, "tarifs.md", 1)
    _check_blame(result, c[1], "Koffi Mensah", "Créer la page des tarifs", "Ligne 1 de tarifs.md")


def test_blame_sans_w_garde_le_commit_des_espaces(scene):
    repo, c = scene
    result = who_wrote_line(repo, "tarifs.md", 4)
    _check_blame(
        result,
        c[3],
        "Koffi Mensah",
        "Mettre une espace avant les deux-points",
        "Ligne 4 de tarifs.md, sans ignore_whitespace",
    )


def test_blame_avec_w_remonte_au_vrai_changement(scene):
    repo, c = scene
    result = who_wrote_line(repo, "tarifs.md", 4, ignore_whitespace=True)
    _check_blame(
        result,
        c[2],
        "Aïcha Diallo",
        "Ajouter l'huile et la livraison",
        "Ligne 4 de tarifs.md, avec ignore_whitespace=True (option -w)",
    )


def test_blame_fichier_dans_un_sous_dossier(scene):
    repo, c = scene
    result = who_wrote_line(repo, "pages/livraison.md", 2)
    _check_blame(
        result, c[5], "Koffi Mensah", "Livrer aussi à Kpalimé", "Ligne 2 de pages/livraison.md"
    )


def test_blame_ligne_modifiee_sans_commit(scene):
    repo, c = scene
    modified = TARIFS_V4.replace("750 FCFA", "800 FCFA")
    (repo / "tarifs.md").write_text(modified, encoding="utf-8")

    with pytest.raises(ValueError):
        who_wrote_line(repo, "tarifs.md", 2)

    assert (repo / "tarifs.md").read_text(encoding="utf-8") == modified, (
        "Ta fonction a changé tarifs.md sur le disque : elle doit seulement lire, jamais restaurer."
    )
    # Une autre ligne du même fichier, elle, n'a pas bougé : elle a toujours son commit.
    result = who_wrote_line(repo, "tarifs.md", 3)
    assert result["commit"] == c[1], (
        "Seule la ligne modifiée sur le disque doit être refusée. La ligne 3 n'a pas changé : "
        f"attendu {c[1][:7]}…, obtenu {result['commit']!r}. Ne refuse pas tout un fichier modifié."
    )


def test_blame_refuse_une_ligne_ou_un_fichier_inexistants(scene):
    repo, _ = scene
    with pytest.raises(ValueError):
        who_wrote_line(repo, "tarifs.md", 9)
    with pytest.raises(ValueError):
        who_wrote_line(repo, "tarifs.md", 0)
    with pytest.raises(ValueError):
        who_wrote_line(repo, "prix.md", 1)
    (repo / "galerie.md").write_text("# Galerie\n", encoding="utf-8")
    with pytest.raises(ValueError):
        who_wrote_line(repo, "galerie.md", 1)


def test_blame_refuse_un_dossier_hors_depot(tmp_path):
    folder = tmp_path / "pas-un-depot"
    folder.mkdir()
    (folder / "tarifs.md").write_text(TARIFS_V1, encoding="utf-8")
    with pytest.raises(ValueError):
        who_wrote_line(folder, "tarifs.md", 1)


# ---------------------------------------------------------------------------
# commits_touching_text
# ---------------------------------------------------------------------------


def test_texte_ajoute_et_retire_dans_tout_le_depot(scene):
    repo, c = scene
    result = commits_touching_text(repo, "700 FCFA")
    expected = [c[5], c[4], c[1]]
    assert isinstance(result, list), f"commits_touching_text doit renvoyer une liste, pas {result!r}."
    assert result == expected, (
        "« 700 FCFA » est ajouté par le 1er commit, retiré par le 4e, puis ajouté par le 5e. "
        f"Attendu (du plus récent au plus ancien, hash complets) : {[h[:7] for h in expected]}. "
        f"Obtenu : {result!r}. Vérifie -S (pas --grep, qui lit les messages) et --format=%H."
    )
    assert c[6] not in result, (
        "Le 6e commit cite « 700 FCFA » dans son message seulement : -S cherche dans les "
        "changements, pas dans les messages."
    )


def test_texte_present_avant_et_apres_le_commit(scene):
    repo, c = scene
    result = commits_touching_text(repo, "Savon noir")
    assert result == [c[1]], (
        "« Savon noir » est ajouté par le 1er commit. Le 4e change le prix sur la même ligne, "
        "mais « Savon noir » y reste une fois : -S ne le garde pas. "
        f"Attendu : [{c[1][:7]}…]. Obtenu : {result!r}. As-tu utilisé -G au lieu de -S ?"
    )


def test_texte_d_un_seul_commit(scene):
    repo, c = scene
    result = commits_touching_text(repo, "Sokodé")
    assert result == [c[2]], (
        f"« Sokodé » n'apparaît qu'au 2e commit. Attendu : [{c[2][:7]}…], obtenu : {result!r}."
    )


def test_texte_limite_a_un_fichier(scene):
    repo, c = scene
    in_tarifs = commits_touching_text(repo, "700 FCFA", "tarifs.md")
    assert in_tarifs == [c[4], c[1]], (
        "Avec path='tarifs.md', seuls les commits qui changent ce fichier comptent : "
        f"attendu {[c[4][:7], c[1][:7]]}, obtenu {in_tarifs!r}. Ajoute -- puis le chemin."
    )
    in_delivery = commits_touching_text(repo, "700 FCFA", "pages/livraison.md")
    assert in_delivery == [c[5]], (
        "Avec path='pages/livraison.md', seul le 5e commit compte : "
        f"attendu [{c[5][:7]}…], obtenu {in_delivery!r}."
    )


def test_texte_introuvable_donne_une_liste_vide(scene):
    repo, _ = scene
    assert commits_touching_text(repo, "Dapaong") == [], (
        "Aucun commit n'ajoute ni ne retire « Dapaong » : la fonction doit renvoyer [] sans erreur."
    )
    assert commits_touching_text(repo, "700 FCFA", "prix.md") == [], (
        "Aucun fichier prix.md n'existe : la fonction doit renvoyer [], sans erreur. "
        "Sans les deux tirets --, Git refuse un chemin qu'il ne connaît pas."
    )


def test_texte_vide_refuse(scene):
    repo, _ = scene
    with pytest.raises(ValueError):
        commits_touching_text(repo, "")


# ---------------------------------------------------------------------------
# file_at_commit
# ---------------------------------------------------------------------------


def test_fichier_tel_qu_il_etait(scene):
    repo, c = scene
    content = file_at_commit(repo, c[2], "tarifs.md")
    assert content == TARIFS_V2.rstrip("\n"), (
        "Au 2e commit, tarifs.md avait 4 lignes, dont l'huile sans espace avant les deux-points.\n"
        f"Attendu :\n{TARIFS_V2}\nObtenu :\n{content}\n"
        "Utilise git show <commit>:<fichier>, avec les deux-points et sans espace."
    )
    assert _status(repo) == "", (
        "Lire un fichier passé ne doit rien changer dans le dossier de travail "
        f"(git status --porcelain affiche : {_status(repo)!r})."
    )
    assert (repo / "tarifs.md").read_text(encoding="utf-8") == TARIFS_V4, (
        "tarifs.md a changé sur le disque : ta fonction doit seulement afficher l'ancienne version."
    )


def test_fichier_d_un_sous_dossier_avec_hash_court(scene):
    repo, c = scene
    content = file_at_commit(repo, c[5][:7], "pages/livraison.md")
    assert content == LIVRAISON_V2.rstrip("\n"), (
        f"Attendu :\n{LIVRAISON_V2}\nObtenu :\n{content}\n"
        "Le hash court (7 caractères) doit marcher, et le chemin part de la racine du dépôt."
    )
    older = file_at_commit(repo, c[2], "pages/livraison.md")
    assert older == LIVRAISON_V1.rstrip("\n"), (
        f"Au 2e commit, pages/livraison.md ne contenait que Sokodé. Obtenu : {older!r}"
    )


def test_fichier_du_dernier_commit_et_non_du_disque(scene):
    repo, _ = scene
    (repo / "tarifs.md").write_text("Brouillon\n", encoding="utf-8")
    content = file_at_commit(repo, "HEAD", "tarifs.md")
    assert content == TARIFS_V4.rstrip("\n"), (
        "file_at_commit(repo, 'HEAD', ...) doit lire le fichier rangé dans le dernier commit, "
        f"pas celui du disque. Obtenu : {content!r}"
    )
    assert (repo / "tarifs.md").read_text(encoding="utf-8") == "Brouillon\n", (
        "La modification non enregistrée de tarifs.md a été perdue : ne restaure aucun fichier."
    )


def test_fichier_absent_de_ce_commit(scene):
    repo, c = scene
    with pytest.raises(ValueError):
        file_at_commit(repo, c[1], "pages/livraison.md")


def test_commit_inconnu(scene):
    repo, _ = scene
    with pytest.raises(ValueError):
        file_at_commit(repo, "f" * 40, "tarifs.md")


def test_commit_ou_chemin_vide(scene):
    repo, c = scene
    with pytest.raises(ValueError):
        file_at_commit(repo, c[2], "")
    with pytest.raises(ValueError):
        file_at_commit(repo, "", "tarifs.md")
