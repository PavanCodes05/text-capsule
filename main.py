import argparse

parser = argparse.ArgumentParser(
    prog="SecureTextTransfer",
    description="This program helps to encrypt and decrypt text messages"
)

parser.add_argument("name")

args = parser.parse_args()

print(args.name)