#!/usr/bin/env python3
"""Verificador local de força de senha.

A senha é lida sem aparecer na tela e não é salva nem enviada.
"""

import getpass
import math
import re
import sys

COMMON = {
    "123456", "123456789", "password", "senha", "qwerty", "abc123",
    "111111", "12345678", "admin", "iloveyou", "senha123", "000000",
}


def charset_size(password: str) -> int:
    size = 0
    if re.search(r"[a-z]", password):
        size += 26
    if re.search(r"[A-Z]", password):
        size += 26
    if re.search(r"\d", password):
        size += 10
    if re.search(r"[^A-Za-z0-9]", password):
        size += 32
    return size or 1


def evaluate(password: str) -> dict:
    notes = []
    length = len(password)
    entropy = length * math.log2(charset_size(password)) if password else 0.0

    if password.lower() in COMMON:
        notes.append("Está entre as senhas mais comuns.")
        entropy = min(entropy, 10)
    if length < 12:
        notes.append("Use pelo menos 12 caracteres.")
    if not re.search(r"[a-z]", password):
        notes.append("Inclua letras minúsculas.")
    if not re.search(r"[A-Z]", password):
        notes.append("Inclua letras maiúsculas.")
    if not re.search(r"\d", password):
        notes.append("Inclua números.")
    if not re.search(r"[^A-Za-z0-9]", password):
        notes.append("Inclua símbolos.")
    if re.search(r"(.)\1\1", password):
        notes.append("Evite o mesmo caractere repetido três vezes seguidas.")
    if re.search(r"(0123|1234|2345|3456|4567|5678|6789|abcd|qwer)", password.lower()):
        notes.append("Evite sequências óbvias.")

    if entropy < 40:
        label = "fraca"
    elif entropy < 60:
        label = "razoável"
    elif entropy < 80:
        label = "forte"
    else:
        label = "muito forte"

    return {"length": length, "entropy": round(entropy, 1), "label": label, "notes": notes}


def main() -> int:
    if sys.stdin.isatty():
        password = getpass.getpass("Digite a senha (não aparece na tela): ")
    else:
        password = sys.stdin.readline().rstrip("\n")

    result = evaluate(password)
    print(f"Comprimento: {result['length']}")
    print(f"Entropia estimada: {result['entropy']} bits")
    print(f"Classificação: {result['label']}")
    if result["notes"]:
        print("Sugestões:")
        for note in result["notes"]:
            print(f"- {note}")
    else:
        print("Nenhum ponto fraco óbvio encontrado.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
