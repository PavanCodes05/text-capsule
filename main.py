# Imports
import argparse

# Parser Declaration
parser = argparse.ArgumentParser(
    prog="SecureTextTransfer",
    description="This program helps to encrypt and decrypt text messages"
)

# Arguments
parser.add_argument("plaintext")
parser.add_argument("-algo", help="Choose Vigenere or AES", default="Vigenere", choices=["Vigenere", "AES"])
# Parse Arguments
args = parser.parse_args()

plaintext = args.plaintext
if args.algo: algo = args.algo

# TODO: Cryptography

# Choice of algos 1. Vigenère Cipher 2. AES

# Vigenere Cipher -> key, encrypt, decrypt
def key_gen():
    pass

def generate_vigenere_table():
    pass

def encrypt(plaintext, key):
    pass

def decrypt(encrypted_text, key):
    pass

# Output
print(plaintext)
if algo:
    print(algo)
