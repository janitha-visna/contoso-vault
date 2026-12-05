ALPHABET_SIZE = 26


# Step 1: Shift a single character
def shift_char(character: str, key: int) -> str:

    if "a" <= character <= "z":

        shifted_position = ord(character) + key

        if shifted_position > ord("z"):
            shifted_position -= ALPHABET_SIZE

        if shifted_position < ord("a"):
            shifted_position += ALPHABET_SIZE

        return chr(shifted_position)

    elif "A" <= character <= "Z":

        shifted_position = ord(character) + key

        if shifted_position > ord("Z"):
            shifted_position -= ALPHABET_SIZE

        if shifted_position < ord("A"):
            shifted_position += ALPHABET_SIZE

        return chr(shifted_position)

    else:
        return character


# Step 2: Encrypt the entire message
def encrypt(message: str, key: int) -> str:

    ciphertext = ""

    for character in message:
        ciphertext += shift_char(character, key)

    return ciphertext


# Step 3: Decrypt the entire message
def decrypt(ciphertext: str, key: int) -> str:

    return encrypt(ciphertext, -key)


# Step 4: Main program
message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)

print("Ciphertext:", ciphertext)

plaintext: str = decrypt(ciphertext, key)

print("Plaintext:", plaintext)

assert plaintext == message


# print(shift_char("A", 3))
# print(shift_char("z", 1))
# print(shift_char("Y", 25))
# print(shift_char("c", -3))
# print(shift_char("7", 5))
# print(shift_char(" ", 3))


# print(encrypt("Meet at Contoso HQ!", 3))
# print(encrypt("Contoso HQ", 25))
# print(encrypt("Contoso HQ", 0))


# print(decrypt("Phhw dw Frqwrvr KT!", 3))
# print(decrypt("Ydaqz ynmd 42, qnnl 7.", 25))
