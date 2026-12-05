ALPHABET_SIZE = 26


# Shift a single character
def shift_char(character: str, key: int) -> str:

    if "a" <= character <= "z":
        shifted_position = ord(character) + key
        shifted_position = (shifted_position - ord("a")) % ALPHABET_SIZE
        return chr(shifted_position + ord("a"))

    elif "A" <= character <= "Z":
        shifted_position = ord(character) + key
        shifted_position = (shifted_position - ord("A")) % ALPHABET_SIZE
        return chr(shifted_position + ord("A"))

    else:
        return character


# Encrypt the entire message
def encrypt(message: str, key: int) -> str:

    ciphertext = ""

    for character in message:
        ciphertext += shift_char(character, key)

    return ciphertext


# Decrypt the entire message
def decrypt(message: str, key: int) -> str:

    plaintext = ""

    for character in message:
        plaintext += shift_char(character, -key)

    return plaintext


# Main program
message = input("Enter your message: ")
key = int(input("Enter encryption key: "))

ciphertext = encrypt(message, key)

print("Encrypted message:", ciphertext)

plaintext = decrypt(ciphertext, key)

print("Decrypted message:", plaintext)

# Verify round trip
assert plaintext == message

print("Round-trip verification successful!")
