# Imports
import argparse

# Parser Declaration
parser = argparse.ArgumentParser(
    prog="SecureTextTransfer",
    description="This program helps to encrypt and decrypt text messages"
)

# Arguments - plaintext, key if needed, algorithm choice, encryption or decryption, if encryption key not needed if decryption key is necessary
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

def key_expansion(plain_text, key):
    # Expand the key length to match the plaintext length
    idx = 0
    while len(key) < len(plain_text):
        key += key[idx]
        idx += 1

        if idx == len(key) - 1:
            idx = 0
    
    return key

def generate_vigenere_table():
    table = []
    
    for outer in range(65, 91):
        temp = []
        for inner_one in range(outer, 91):
            temp.append(inner_one)
        for inner_two in range(65, outer):
            temp.append(inner_two)

        table.append(temp)
    
    return table

def encrypt(plain_text, key, table):
    encrypted_message = ""

    for i in range(len(plain_text)):
        row_idx = ord(plain_text[i]) - ord("A")
        col_idx = ord(key[i]) - ord("A")

        encrypted_message += chr(table[row_idx][col_idx])
    
    
    return encrypted_message


def decrypt(encrypted_text, key, table):
    pass

# Variables
plain_text = plaintext

key = key_gen()
key_expanded = key_expansion(plain_text, key)

table = generate_vigenere_table()

encrypted_message = encrypt(plain_text, key_expanded, table)
# Output

print(encrypted_message)