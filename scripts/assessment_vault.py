#!/usr/bin/env python3
"""Encrypt or decrypt assessment records. Requires Python cryptography."""
import argparse
import base64
import json
import os
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encode(data):
    return base64.b64encode(data).decode("ascii")

def decode(text):
    return base64.b64decode(text, validate=True)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["seal", "open"])
    parser.add_argument("--key", required=True, type=Path)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--context", help="Record identifier, required for seal")
    args = parser.parse_args()
    key = decode(json.loads(args.key.read_text())["key_b64"])
    if len(key) != 32:
        raise ValueError("Expected a 32-byte AES key")
    cipher = AESGCM(key)
    if args.action == "seal":
        if not args.context:
            parser.error("--context is required for seal")
        nonce = os.urandom(12)
        ciphertext = cipher.encrypt(nonce, args.input.read_bytes(), args.context.encode())
        envelope = {"format": "aes-256-gcm-v1", "context": args.context,
                    "nonce_b64": encode(nonce), "ciphertext_b64": encode(ciphertext)}
        args.output.write_text(json.dumps(envelope, indent=2) + "\n")
    else:
        envelope = json.loads(args.input.read_text())
        if envelope["format"] != "aes-256-gcm-v1":
            raise ValueError("Unsupported format")
        plain = cipher.decrypt(decode(envelope["nonce_b64"]),
                               decode(envelope["ciphertext_b64"]),
                               envelope["context"].encode())
        args.output.write_bytes(plain)

if __name__ == "__main__":
    main()
