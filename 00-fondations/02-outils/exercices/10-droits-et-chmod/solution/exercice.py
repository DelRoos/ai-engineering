"""Solution de référence : droits sur les fichiers, chmod et Permission denied.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations

_TYPE_LABELS = {
    "-": "fichier",
    "d": "dossier",
    "l": "lien",
}

_BIT_VALUES = {
    "r": 4,
    "w": 2,
    "x": 1,
}

_RELATION_INDEX = {
    "u": 0,
    "g": 1,
    "o": 2,
}


def _block_to_octal(block: str) -> str:
    """Convertit un bloc de 3 caractères (ex. 'r-x') en chiffre octal."""
    expected = ("r", "w", "x")
    total = 0
    for ch, letter in zip(block, expected, strict=True):
        if ch == letter:
            total += _BIT_VALUES[letter]
        elif ch != "-":
            raise ValueError(f"Caractère de droit invalide : {ch!r} dans {block!r}.")
    return str(total)


def _validate_octal(octal_mode: str) -> None:
    """Vérifie qu'une chaîne représente bien 3 chiffres octaux ('0' à '7')."""
    if len(octal_mode) != 3 or any(ch not in "01234567" for ch in octal_mode):
        raise ValueError(f"Mode octal invalide : {octal_mode!r} (attendu : 3 chiffres 0-7).")


def parse_ls_permissions(ls_line: str) -> dict[str, str]:
    """Analyse les droits d'une ligne `ls -l` (type, blocs u/g/o et mode octal)."""
    tokens = ls_line.strip().split()
    if not tokens:
        raise ValueError("La ligne ls -l est vide.")

    perms = tokens[0]
    if len(perms) != 10 or perms[0] not in _TYPE_LABELS:
        raise ValueError(f"Chaîne de droits invalide : {perms!r}.")

    u_block = perms[1:4]
    g_block = perms[4:7]
    o_block = perms[7:10]
    octal = _block_to_octal(u_block) + _block_to_octal(g_block) + _block_to_octal(o_block)

    return {
        "type": _TYPE_LABELS[perms[0]],
        "u": u_block,
        "g": g_block,
        "o": o_block,
        "octal": octal,
    }


def apply_chmod(current_octal: str, mode: str) -> str:
    """Applique un mode `chmod` octal ('755') ou symbolique ('u+x,go-w') à un mode octal."""
    _validate_octal(current_octal)
    cleaned = mode.strip()
    if not cleaned:
        raise ValueError("Le mode chmod ne peut pas être vide.")

    # Mode octal complet : remplace directement les 9 bits.
    if len(cleaned) == 3 and all(ch in "01234567" for ch in cleaned):
        return cleaned

    values = [int(ch) for ch in current_octal]
    for clause in cleaned.split(","):
        if not clause:
            raise ValueError(f"Clause symbolique vide dans {mode!r}.")

        op_pos = -1
        for idx, ch in enumerate(clause):
            if ch in "+-=":
                op_pos = idx
                break
        if op_pos <= 0:
            raise ValueError(f"Clause symbolique invalide : {clause!r}.")

        who_part = clause[:op_pos]
        op = clause[op_pos]
        perm_part = clause[op_pos + 1 :]

        if any(ch not in "ugoa" for ch in who_part):
            raise ValueError(f"Cible invalide dans {clause!r} (attendu : u, g, o, a).")
        if any(ch not in "rwx" for ch in perm_part):
            raise ValueError(f"Droit invalide dans {clause!r} (attendu : r, w, x).")
        if op in "+-" and not perm_part:
            raise ValueError(f"Précise au moins un droit (r, w, x) dans {clause!r}.")

        mask = 0
        for ch in perm_part:
            mask |= _BIT_VALUES[ch]

        targets = [0, 1, 2] if "a" in who_part else [_RELATION_INDEX[ch] for ch in dict.fromkeys(who_part)]
        for target_idx in targets:
            if op == "+":
                values[target_idx] |= mask
            elif op == "-":
                values[target_idx] &= ~mask & 7
            else:
                values[target_idx] = mask

    return "".join(str(v) for v in values)


def diagnose_permission_denied(
    entry_type: str,
    octal_mode: str,
    relation: str,
    action: str,
) -> dict[str, object]:
    """Vérifie si une action est autorisée et propose le `chmod` correctif si besoin."""
    if entry_type not in {"fichier", "dossier"}:
        raise ValueError(f"Type inconnu : {entry_type!r} ('fichier' ou 'dossier' attendu).")
    if relation not in _RELATION_INDEX:
        raise ValueError(f"Relation inconnue : {relation!r} ('u', 'g' ou 'o' attendu).")
    _validate_octal(octal_mode)

    if entry_type == "fichier":
        action_to_bit = {"read": "r", "write": "w", "execute": "x"}
    else:
        action_to_bit = {"ls": "r", "read": "r", "write": "w", "cd": "x", "execute": "x"}

    if action not in action_to_bit:
        raise ValueError(f"Action invalide pour un {entry_type} : {action!r}.")

    needed_bit = action_to_bit[action]
    current_value = int(octal_mode[_RELATION_INDEX[relation]])
    allowed = bool(current_value & _BIT_VALUES[needed_bit])

    return {
        "allowed": allowed,
        "missing_bit": None if allowed else needed_bit,
        "suggested_chmod": None if allowed else f"{relation}+{needed_bit}",
    }
