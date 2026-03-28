#!/usr/bin/env python3
"""substitution - Substitution cipher with custom alphabet mapping."""
import sys, string, random
def encrypt(text, key):
    table = str.maketrans(string.ascii_lowercase + string.ascii_uppercase,
                          key.lower() + key.upper())
    return text.translate(table)
def decrypt(text, key):
    table = str.maketrans(key.lower() + key.upper(),
                          string.ascii_lowercase + string.ascii_uppercase)
    return text.translate(table)
def gen_key(seed=None):
    alpha = list(string.ascii_lowercase)
    if seed: random.seed(seed)
    random.shuffle(alpha)
    return "".join(alpha)
if __name__ == "__main__":
    if len(sys.argv) < 2: print("Usage: substitution <genkey|encrypt|decrypt> ..."); sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "genkey": print(gen_key(sys.argv[2] if len(sys.argv) > 2 else None))
    elif cmd in ("encrypt","decrypt"):
        key, text = sys.argv[2], " ".join(sys.argv[3:])
        print(encrypt(text, key) if cmd == "encrypt" else decrypt(text, key))
