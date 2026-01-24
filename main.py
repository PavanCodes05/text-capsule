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
# algo = args.algorithm

# TODO: Cryptography

# Choice of algos 1. Vigenère Cipher 2. AES



# Output
print(plaintext)
if args.algo:
    print(args.algo)
# print(algo)