# Зчитування всіх рядків до кінця вводу
while True:
    try:
        s = input()
        # Вибираємо лише цифри з рядка
        digits = ''.join(ch for ch in s if ch.isdigit())
        print(digits)
    except EOFError:
        break
