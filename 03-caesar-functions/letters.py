def count_letters(message: str) -> int:

    count: int = 0

    for character in message:

        char_code = ord(character)

        if (65 <= char_code <= 90) or (97 <= char_code <= 122):
            count += 1

    return count


message = input("Enter your message: ")

total = count_letters(message)

print("Number of letters:", total)
