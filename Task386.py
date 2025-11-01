def compress_binary(binary: str) -> str:
    result = ""
    zeros = 0  # рахуємо кількість нулів перед '1'

    for ch in binary:
        if ch == '0':
            zeros += 1
        else:  # коли зустріли '1'
            result += chr(ord('a') + zeros)
            zeros = 0  # обнуляємо лічильник нулів

    return result


# --- Основна частина програми ---
while True:
    try:
        line = input().strip()
        if not line:  # якщо порожній рядок — завершуємо
            break
        print(compress_binary(line))
    except EOFError:
        break
