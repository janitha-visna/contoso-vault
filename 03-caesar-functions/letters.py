def count_letters(message: str) -> int:

    count: int = 0
    character: str

    for character in message:
        if character.isalpha():
            count += 1

    return count


message: str = input("Message: ")

total: int = count_letters(message)

print("Letters:", total)


# print(count_letters("Contoso HQ"))
# print(count_letters("TEA-250G"))
# print(count_letters("2026-11-01"))
# print(count_letters(""))
