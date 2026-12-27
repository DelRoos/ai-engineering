"""Prépare les reçus de la journée (programme du mini-exercice 1)."""

from fees import compute_fee

PHONES = [f"+237600{number:06}" for number in range(8000)]


def mask_phone(phone):
    """Remplace par * tous les chiffres, sauf les deux derniers."""
    masked = ""
    for position, sign in enumerate(phone):
        if position < len(phone) - 2 and sign.isdigit():
            masked += "*"
        else:
            masked += sign
    return masked


def format_receipt(phone, amount):
    """Renvoie la ligne d'un reçu."""
    return f"{mask_phone(phone)} ; {amount} ; {compute_fee(amount)}"


def build_receipts(phones):
    """Renvoie tous les reçus."""
    receipts = []
    for phone in phones:
        receipts.append(format_receipt(phone, 20_000))
    return receipts


def main():
    print(len(build_receipts(PHONES)), "reçus")


if __name__ == "__main__":
    main()
