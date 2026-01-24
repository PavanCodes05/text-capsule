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
    return "AYUSH"

def generate_vigenere_table():
    table = []
    
    for outer in range(65, 91):
        temp = []
        for inner_one in range(outer, 91):
            temp.append(inner_one)
        for inner_two in range(outer):
            temp.append(inner_two)

        table.append(temp)
    
    return table

def decrypt(encrypted_text, key, table):
    pass

# Variables
key = key_gen()
table = generate_vigenere_table()


# Output
print(plaintext)
if algo:
    print(algo)
print(chr(table[ord("A") - ord("A")][ord("B") - ord("A")]))
