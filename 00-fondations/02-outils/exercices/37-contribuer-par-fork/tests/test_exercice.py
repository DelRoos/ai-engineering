"""Tests de l'exercice « Contribuer par un fork ».

La scène est construite une seule fois, puis copiée pour chaque test. Elle contient trois dépôts :
- koffi.git : un dépôt nu, qui joue le dépôt de Koffi sur GitHub ;
- fork.git : un dépôt nu fait avec git clone --bare, qui joue le fork d'Aïcha ;
- aicha : un clone du fork, le PC d'Aïcha (origin = le fork, upstream = le dépôt de Koffi).
Les URL des remotes sont relatives (../fork.git) : chaque copie pousse dans sa propre copie du fork.
Aucun réseau. Les tests vérifient l'état des dépôts, jamais le texte de Git.
"""

import shutil
import subprocess
from datetime import UTC, datetime

import pytest
from exercice import prepare_contribution


def _isolate(monkeypatch, folder):
    """Isole Git de la configuration de la machine : aucun éditeur, aucune saisie, aucun SSH."""
    empty_config = folder / "gitconfig-vide"
    empty_config.write_text("", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty_config))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_PAGER", "cat")
    monkeypatch.setenv("GIT_EDITOR", "true")
    monkeypatch.setenv("GIT_TERMINAL_PROMPT", "0")
    monkeypatch.setenv("GIT_SSH_COMMAND", "false")
    monkeypatch.setenv("LANG", "C")
    monkeypatch.setenv("LC_ALL", "C")
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        monkeypatch.delenv(name, raising=False)


@pytest.fixture(autouse=True)
def isolate_git(tmp_path, monkeypatch):
    _isolate(monkeypatch, tmp_path)


# ---------------------------------------------------------------------------
# Outils pour préparer et lire la scène
# ---------------------------------------------------------------------------


def _git(repo, *args, stdin=None):
    """Lance une commande Git dans `repo` et renvoie sa sortie (erreur si Git échoue)."""
    result = subprocess.run(["git", *args], cwd=repo, capture_output=True, input=stdin, check=True)
    return result.stdout.decode("utf-8").strip()


def _data(text):
    """Un bloc « data » de git fast-import : la taille en octets, puis le texte."""
    raw = text.encode("utf-8")
    return b"data %d\n" % len(raw) + raw + b"\n"


KOFFI = "Koffi Mensah <koffi@example.com>"
AICHA = "Aïcha Diallo <aicha@example.com>"


def _commit_stream(branch, day, message, files, parent=None, author=KOFFI):
    """Un commit pour git fast-import, daté du `day` novembre 2026."""
    when = int(datetime(2026, 11, day, 9, tzinfo=UTC).timestamp())
    who = f"{author} {when} +0000"
    stream = f"commit refs/heads/{branch}\n".encode()
    stream += f"author {who}\ncommitter {who}\n".encode() + _data(message)
    if parent is not None:
        stream += f"from {parent}\n".encode()
    for name, content in files.items():
        stream += f"M 100644 inline {name}\n".encode() + _data(content)
    return stream + b"\n"


README = "# Coopérative de karité de Kara\n\nBoutique : Lomé, quartier Bè\n"
PRIX = "# Prix du beurre de karité\n\n- Pot de 250 g : 1 500 FCFA\n"


def _refs(repo):
    """Les branches d'un dépôt : {nom complet: (hash, branche amont)}."""
    output = _git(repo, "for-each-ref", "--format=%(refname) %(objectname) %(upstream:short)")
    refs = {}
    for line in output.splitlines():
        name, commit, *upstream = line.split(" ")
        refs[name] = (commit, upstream[0] if upstream else "")
    return refs


def _state(root):
    """Tout ce que la fonction pourrait changer, dans les trois dépôts."""
    clone = root / "aicha"
    return {
        "clone": _refs(clone),
        "head": (clone / ".git" / "HEAD").read_text(encoding="utf-8").strip(),
        "status": _git(clone, "status", "--porcelain"),
        "fork": _refs(root / "fork.git"),
        "koffi": _refs(root / "koffi.git"),
    }


def _build_scene(root):
    """Construit les trois dépôts de la scène et renvoie l'état de départ.

    Koffi : main avec 2 commits. Aïcha a fait un fork, y a poussé une branche
    page-prix-du-marche, puis l'a récupérée dans son clone (HEAD est resté dessus). Ensuite,
    elle a corrigé README.md directement sur GitHub, dans son fork : le main du fork a un commit
    que son clone n'a pas encore. Les commits sont créés avec git fast-import : c'est bien plus
    rapide que git add, git commit et git push.
    """
    koffi = root / "koffi.git"
    koffi.mkdir()
    _git(koffi, "init", "-q", "--bare", "-b", "main")
    stream = _commit_stream("main", 2, "Accueil du site", {"README.md": README})
    stream += _commit_stream("main", 9, "Page des prix", {"prix.md": PRIX})
    _git(koffi, "fast-import", "--quiet", stdin=stream)

    _git(root, "clone", "-q", "--bare", "koffi.git", "fork.git")
    fork = root / "fork.git"
    marche = _commit_stream(
        "page-prix-du-marche", 12, "Ajoute les prix du marché",
        {"marche.md": "Prix au marché de Kara : 1 400 FCFA\n"},
        parent="refs/heads/main^0", author=AICHA,
    )
    _git(fork, "fast-import", "--quiet", stdin=marche)

    _git(
        root, "clone", "-q", "-c", "user.name=Aïcha Diallo", "-c", "user.email=aicha@example.com",
        "-c", "remote.upstream.url=../koffi.git", "fork.git", "aicha",
    )
    clone = root / "aicha"
    # URL relative : chaque copie de la scène pousse dans sa propre copie du fork.
    _git(clone, "config", "--local", "remote.origin.url", "../fork.git")
    # Crée la branche locale page-prix-du-marche, qui suit origin/page-prix-du-marche.
    _git(clone, "switch", "-q", "page-prix-du-marche")

    fix = _commit_stream(
        "main", 20, "Corrige l'adresse de la boutique",
        {"README.md": README.replace("quartier Bè", "quartier Tokoin")},
        parent="refs/heads/main^0", author=AICHA,
    )
    _git(fork, "fast-import", "--quiet", stdin=fix)
    return _state(root)


@pytest.fixture(scope="session")
def template(tmp_path_factory):
    """Construit la scène une seule fois : chaque test en reçoit une copie neuve.

    Une commande Git peut prendre un dixième de seconde sur certains PC :
    copier trois dossiers est bien plus rapide que de tout refaire.
    """
    root = tmp_path_factory.mktemp("modele") / "scene"
    root.mkdir()
    with pytest.MonkeyPatch.context() as mp:
        _isolate(mp, root.parent)
        return root, _build_scene(root)


@pytest.fixture
def scene(tmp_path, template):
    """Copie neuve de la scène : (dossier des trois dépôts, état de départ)."""
    root, start = template
    return shutil.copytree(root, tmp_path / "scene"), start


FORK = "aicha-diallo-kara/site-karite"


def _hash(state, repo, ref):
    """Le hash d'une branche dans l'état d'un dépôt ("" si elle n'existe pas)."""
    return state[repo].get(ref, ("", ""))[0]


def _check_pushed(root, start, branch, file_name, content, message):
    """Vérifie une contribution réussie et renvoie l'état d'arrivée."""
    clone = root / "aicha"
    end = _state(root)
    tip = _hash(end, "clone", f"refs/heads/{branch}")
    fork_main = _hash(start, "fork", "refs/heads/main")

    assert tip, f"La branche {branch!r} n'existe pas dans le clone d'Aïcha. Crée-la avec git switch -c."
    assert end["head"] == f"ref: refs/heads/{branch}", (
        f"À la fin, tu dois être sur la branche {branch!r}. .git/HEAD contient : {end['head']!r}."
    )
    assert _hash(end, "fork", f"refs/heads/{branch}") == tip, (
        f"Le fork (origin) doit avoir la branche {branch!r}, au même commit {tip[:7]} que le clone. "
        f"Branches du fork : {sorted(end['fork'])}. Pousse-la avec git push vers origin."
    )
    assert end["koffi"] == start["koffi"], (
        "Le dépôt de Koffi ne doit pas changer : Aïcha n'y écrit pas. "
        f"Branches de Koffi : {sorted(end['koffi'])}. Pousse vers origin, pas vers upstream."
    )
    assert _hash(end, "fork", "refs/heads/main") == fork_main, (
        "Le main du fork ne doit pas bouger : la contribution vit sur sa propre branche. "
        "As-tu fait le commit sur main ?"
    )
    assert _hash(end, "clone", "refs/heads/main") == fork_main, (
        f"Le main du clone doit être à jour avec le fork ({fork_main[:7]}) et sans le commit de la "
        f"contribution. Il est sur {_hash(end, 'clone', 'refs/heads/main')[:7]}. "
        "Lance git pull sur main, puis git switch -c avant le commit."
    )
    upstream = end["clone"][f"refs/heads/{branch}"][1]
    assert upstream == f"origin/{branch}", (
        f"La branche {branch!r} doit suivre origin/{branch}. Branche amont obtenue : "
        f"{upstream or 'aucune'}. As-tu oublié l'option -u de git push ?"
    )

    # Une seule commande : le parent, le message, puis la liste des fichiers du commit.
    parent, body, names = _git(clone, "show", "--format=%P%x00%B%x00", "--name-only", tip).split("\0")
    assert parent == fork_main, (
        f"Le commit doit partir du main à jour du fork ({fork_main[:7]}, « Corrige l'adresse "
        f"de la boutique »). Son parent est {parent[:7]}. Lance git switch main puis git pull, "
        "et crée la branche ensuite. Il faut un seul commit, pas plusieurs."
    )
    assert body.strip() == message, (
        f"Message du commit attendu : {message!r}. Obtenu : {body.strip()!r}."
    )
    changed = names.split()
    assert changed == [file_name], (
        f"Le commit doit contenir le seul fichier {file_name!r}. Il contient : {changed}."
    )
    written = (clone / file_name).read_text(encoding="utf-8")
    assert written == content, f"{file_name} doit contenir {content!r}. Il contient {written!r}."
    assert end["status"] == "", (
        f"À la fin, le working tree doit être propre. git status --porcelain montre : {end['status']!r}."
    )
    return end


# ---------------------------------------------------------------------------
# Les contributions qui réussissent
# ---------------------------------------------------------------------------


def test_nouvelle_page_poussee_vers_le_fork(scene):
    root, start = scene
    content = "# Horaires\n\n- Boutique de Lomé : de 8 h à 17 h\n- Marché de Kara : le samedi\n"
    message = "Ajoute la page des horaires"

    found = prepare_contribution(
        root / "aicha", "page-horaires", "horaires.md", content, message, FORK
    )

    assert found == {"base": "main", "head_fork": FORK, "compare": "page-horaires"}, (
        "Attendu : {'base': 'main', 'head_fork': "
        f"{FORK!r}, 'compare': 'page-horaires'}}. Obtenu : {found!r}."
    )
    _check_pushed(root, start, "page-horaires", "horaires.md", content, message)


def test_modifier_un_fichier_depuis_main(scene):
    root, start = scene
    clone = root / "aicha"
    _git(clone, "switch", "-q", "main")
    content = PRIX + "- Pot de 500 g : 2 800 FCFA\n"
    # Un message sur plusieurs lignes : un titre, une ligne vide, puis le pourquoi.
    message = "Ajoute le prix du pot de 500 g\n\nLes clientes de Sokodé le demandent."

    # « page-prix » est le début d'une branche qui existe déjà (page-prix-du-marche) :
    # ce n'est pas la même branche, la fonction ne doit pas refuser.
    found = prepare_contribution(clone, "page-prix", "prix.md", content, message, "kossi-tg/kara")

    assert found == {"base": "main", "head_fork": "kossi-tg/kara", "compare": "page-prix"}, (
        "Attendu : {'base': 'main', 'head_fork': 'kossi-tg/kara', 'compare': 'page-prix'}. "
        f"Obtenu : {found!r}. Renvoie head_fork reçu en argument, et le nom de la branche."
    )
    end = _check_pushed(root, start, "page-prix", "prix.md", content, message)
    marche = _hash(start, "clone", "refs/heads/page-prix-du-marche")
    assert _hash(end, "clone", "refs/heads/page-prix-du-marche") == marche, (
        "La branche page-prix-du-marche ne doit pas changer."
    )


# ---------------------------------------------------------------------------
# Les refus : ValueError, et rien ne bouge dans les trois dépôts
# ---------------------------------------------------------------------------


def _expect_refusal(root, start, why, branch, status=""):
    """Vérifie que prepare_contribution lève ValueError sans rien changer."""
    try:
        found = prepare_contribution(
            root / "aicha", branch, "contact.md", "Contact : 90 00 00 00\n", "Ajoute le contact", FORK
        )
    except ValueError:
        pass
    else:
        pytest.fail(
            f"Attendu : une ValueError, car {why}. "
            f"Ta fonction n'a levé aucune erreur et a renvoyé {found!r}."
        )
    end = _state(root)
    assert end["head"] == start["head"], (
        f"Après un refus, tu dois rester sur la branche de départ ({start['head']!r}). "
        f".git/HEAD contient : {end['head']!r}. Fais les vérifications avant git switch."
    )
    assert end["clone"] == start["clone"], (
        "Après un refus, aucune branche du clone ne doit bouger, ni origin/main : "
        "fais les vérifications avant git switch et git pull."
    )
    assert end["fork"] == start["fork"], "Après un refus, le fork ne doit pas changer."
    assert end["koffi"] == start["koffi"], "Après un refus, le dépôt de Koffi ne doit pas changer."
    assert end["status"] == status, (
        f"Après un refus, git status --porcelain doit montrer {status!r}. "
        f"Obtenu : {end['status']!r}."
    )
    assert not (root / "aicha" / "contact.md").exists(), (
        "Après un refus, contact.md ne doit pas être écrit."
    )


def test_refuse_main(scene):
    root, start = scene
    _expect_refusal(root, start, "on ne prépare pas une contribution sur main", "main")


def test_refuse_une_branche_qui_existe(scene):
    root, start = scene
    _expect_refusal(root, start, "la branche page-prix-du-marche existe déjà", "page-prix-du-marche")


def test_refuse_un_fichier_modifie(scene):
    root, start = scene
    marche = root / "aicha" / "marche.md"
    marche.write_text("Prix au marché de Kara : 1 450 FCFA\n", encoding="utf-8")

    _expect_refusal(
        root, start, "marche.md est modifié sans commit", "page-contact", status="M marche.md"
    )
    kept = marche.read_text(encoding="utf-8")
    assert kept == "Prix au marché de Kara : 1 450 FCFA\n", (
        f"La modification de marche.md a été perdue : {kept!r}."
    )


def test_refuse_un_fichier_non_suivi(scene):
    root, start = scene
    (root / "aicha" / "brouillon.txt").write_text("Idées pour la page\n", encoding="utf-8")

    _expect_refusal(
        root, start, "brouillon.txt n'est pas suivi : le working tree n'est pas propre",
        "page-contact", status="?? brouillon.txt",
    )


# ---------------------------------------------------------------------------
# Git refuse une commande : l'erreur doit remonter en ValueError
# ---------------------------------------------------------------------------


def test_push_refuse_par_le_fork(scene):
    root, _ = scene
    # Depuis un autre PC, Aïcha a déjà poussé une branche page-galerie sur son fork.
    # Son clone ne la connaît pas : git branch --list ne la voit pas, le refus vient du push.
    galerie = _commit_stream(
        "page-galerie", 22, "Commence la galerie", {"galerie.md": "Photos du marché\n"},
        parent="refs/heads/main^0", author=AICHA,
    )
    _git(root / "fork.git", "fast-import", "--quiet", stdin=galerie)
    fork_galerie = _hash({"fork": _refs(root / "fork.git")}, "fork", "refs/heads/page-galerie")

    # Même rôle que pytest.raises(ValueError), mais avec un message d'échec en français.
    try:
        found = prepare_contribution(
            root / "aicha", "page-galerie", "galerie.md", "Galerie\n", "Ajoute la galerie", FORK
        )
    except ValueError:
        pass
    else:
        pytest.fail(
            "Attendu : une ValueError, car le fork refuse le push (sa branche page-galerie a un "
            f"commit que ton clone n'a pas). Ta fonction a renvoyé {found!r}. "
            "Laisse remonter l'erreur de _run_git, sans try / except."
        )

    after = _hash({"fork": _refs(root / "fork.git")}, "fork", "refs/heads/page-galerie")
    assert after == fork_galerie, (
        f"La branche page-galerie du fork doit rester sur {fork_galerie[:7]} : Git refuse le push, "
        f"car elle a un commit que ton clone n'a pas. Elle est sur {after[:7]}. "
        "N'utilise jamais git push --force."
    )
