# Imports
import argparse

# Parser Declaration
parser = argparse.ArgumentParser(
    prog="SecureTextTransfer",
    description="This program helps to encrypt and decrypt text messages"
)

# Arguments
parser.add_argument("name")

# Parse Arguments
args = parser.parse_args()

# Cryptography

# Choice of algos 1. Vigenère Cipher 2. AES


# Output