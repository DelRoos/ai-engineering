"""Tests de l'exercice « Fonctions shell et accès distant SSH »."""

import pytest
from exercice import (
    audit_shell_functions,
    build_transfer_command,
    parse_ssh_config,
)


def test_parse_ssh_config():
    cfg = (
        "# Configuration SSH de la cooperative\n"
        "Host kara-prod\n"
        "    Hostname 198.51.100.14\n"
        "    User deploy\n"
        "    Port 2222\n\n"
        "Host kara-test\n"
        "    Hostname 203.0.113.25\n"
        "    User aicha\n"
    )
    parsed = parse_ssh_config(cfg)
    assert parsed == {
        "kara-prod": {"hostname": "198.51.100.14", "user": "deploy", "port": 2222},
        "kara-test": {"hostname": "203.0.113.25", "user": "aicha", "port": 22},
    }, f"Configuration SSH analysée incorrectement : {parsed}"

    for bad_cfg in (
        "",
        "   \n\t",
        "# juste un commentaire\n",
        "Hostname 198.51.100.14\n",
        "Host incomplet\n    User koffi\n",
        "Host bad_directive\n    InvalidLineWithoutValue\n",
        "Host no_user\n    Hostname 1.2.3.4\n",
        "Host badport\n    Hostname 1.2.3.4\n    User koffi\n    Port abc\n",
        "Host badport0\n    Hostname 1.2.3.4\n    User koffi\n    Port 0\n",
        "Host badport65536\n    Hostname 1.2.3.4\n    User koffi\n    Port 65536\n",
    ):
        with pytest.raises(ValueError):
            parse_ssh_config(bad_cfg)

    cfg_max = "Host bord\n    Hostname 10.0.0.1\n    User root\n    Port 65535\n"
    assert parse_ssh_config(cfg_max)["bord"]["port"] == 65535, (
        "Le port maximal 65535 doit être accepté."
    )


def test_build_transfer_command():
    cfg = {"hostname": "203.0.113.25", "user": "aicha", "port": 2200}
    cfg_port22 = {"hostname": "203.0.113.25", "user": "aicha", "port": 22}

    cmd_scp_alias = build_transfer_command(
        "scp", "rapport.md", "/home/aicha/", "kara-test", use_alias=True
    )
    assert cmd_scp_alias == "scp rapport.md kara-test:/home/aicha/", (
        f"Avec alias SSH, scp ne doit pas répéter user ni port : {cmd_scp_alias}"
    )

    cmd_scp_default_port = build_transfer_command(
        "scp", "rapport.md", "/home/aicha/", "kara-test",
        host_config={"hostname": "203.0.113.25", "user": "aicha"},
        use_alias=False,
    )
    assert cmd_scp_default_port == "scp rapport.md aicha@203.0.113.25:/home/aicha/", (
        "Si port est absent de host_config, le port par défaut 22 ne doit pas ajouter -P."
    )

    cmd_scp_port22 = build_transfer_command(
        "scp", "rapport.md", "/home/aicha/", "kara-test", host_config=cfg_port22, use_alias=False
    )
    assert cmd_scp_port22 == "scp rapport.md aicha@203.0.113.25:/home/aicha/", (
        f"Sur le port par défaut 22, scp ne doit pas ajouter -P : {cmd_scp_port22}"
    )

    cmd_scp_direct = build_transfer_command(
        "scp", "./site/*", "/var/www/kara/", "kara-test", host_config=cfg, use_alias=False, recursive=True
    )
    assert cmd_scp_direct == "scp -P 2200 -r ./site/* aicha@203.0.113.25:/var/www/kara/", (
        f"scp sans alias doit utiliser -P majuscule et user@hostname : {cmd_scp_direct}"
    )

    cmd_rsync_direct = build_transfer_command(
        "rsync", "./assets/", "/var/www/kara/assets/", "kara-test", host_config=cfg, use_alias=False
    )
    assert cmd_rsync_direct == (
        'rsync -avz -e "ssh -p 2200" ./assets/ aicha@203.0.113.25:/var/www/kara/assets/'
    ), f"rsync sans alias sur port 2200 doit passer -e \"ssh -p 2200\" : {cmd_rsync_direct}"

    cmd_rsync_port22 = build_transfer_command(
        "rsync", "./assets/", "/var/www/kara/", "kara-test", host_config=cfg_port22, use_alias=False
    )
    assert cmd_rsync_port22 == "rsync -avz ./assets/ aicha@203.0.113.25:/var/www/kara/", (
        f"Sur le port 22, rsync ne doit pas ajouter -e : {cmd_rsync_port22}"
    )

    cmd_rsync_alias = build_transfer_command(
        "rsync", "./site/", "/var/www/kara/", "kara-test", use_alias=True
    )
    assert cmd_rsync_alias == "rsync -avz ./site/ kara-test:/var/www/kara/", (
        f"rsync avec alias SSH doit être compact : {cmd_rsync_alias}"
    )

    with pytest.raises(ValueError):
        build_transfer_command("ftp", "a", "/b", "kara-test")
    with pytest.raises(ValueError):
        build_transfer_command("scp", "", "/b", "kara-test")
    with pytest.raises(ValueError):
        build_transfer_command("scp", "a", "/b", "kara-test", use_alias=False)
    with pytest.raises(ValueError):
        build_transfer_command("scp", "a", "/b", "kara-test", host_config={"hostname": "1.2.3.4"}, use_alias=False)


def test_audit_shell_functions():
    script_fautif = (
        "#!/usr/bin/env bash\n"
        "f() {echo ok;}\n"
        "no_semi() { echo ok }\n"
        "ok_one() { echo ok; }\n"
        "get_archive() {\n"
        '    archive_name="kara-$1.tar.gz"\n'
        '    return "$archive_name"\n'
        "}\n"
        "bad_code() {\n"
        "    return 300\n"
        "}\n"
        "nested_ok() {\n"
        '    local msg="pret"\n'
        "    {\n"
        '        echo "$msg"\n'
        "    }\n"
        "    return $?\n"
        "}\n"
        "after_nested() {\n"
        "    oops=1\n"
        "}\n"
    )
    diags = audit_shell_functions(script_fautif)
    codes = [(d["line"], d["code"]) for d in diags]
    assert codes == [
        (2, "missing_brace_space"),
        (3, "missing_brace_space"),
        (6, "global_var_in_function"),
        (7, "non_numeric_return"),
        (10, "non_numeric_return"),
        (20, "global_var_in_function"),
    ], f"Diagnostics de fonctions attendus : {diags}"

    with pytest.raises(ValueError):
        audit_shell_functions("   ")
