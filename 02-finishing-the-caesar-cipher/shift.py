ALPHABET_SIZE = 26

message = input("Enter your message: ")
key = int(input("Enter encryption key: "))

ciphertext:str = ""

# Encrypt each character in the original message
for character in message:

    if "A" <= character <= "Z":
        # Encrypt uppercase letters
        shifted_position = ord(character) + key
        if shifted_position > ord("Z"):
            shifted_position -= ALPHABET_SIZE

        ciphertext += chr(shifted_position)

    elif "a" <= character <= "z":
        # Encrypt lowercase letters
        shifted_position = ord(character) + key
        if shifted_position > ord("z"):
            shifted_position -= ALPHABET_SIZE

        ciphertext += chr(shifted_position)

    else:
        # Keep spaces, numbers, and special characters unchanged
        ciphertext += character

print("Encrypted message:", ciphertext)


plaintext:str = ""

# Decrypt each character in the encrypted message
for character in ciphertext:

    if "A" <= character <= "Z":
        # Decrypt uppercase letters
        shifted_position = ord(character) - key
        if shifted_position < ord("A"):
            shifted_position += ALPHABET_SIZE

        plaintext += chr(shifted_position)

    elif "a" <= character <= "z":
        # Decrypt lowercase letters
        shifted_position = ord(character) - key
        if shifted_position < ord("a"):
            shifted_position += ALPHABET_SIZE

        plaintext += chr(shifted_position)

    else:
        # Keep spaces, numbers, and special characters unchanged
        plaintext += character

print("Decrypted message:", plaintext)

# Verify that decryption restores the original message
assert plaintext == message
