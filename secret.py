import random

def generate_code():
    parts = []
    for _ in range(4):
        # Генерируем 4-значное число (с ведущими нулями, если меньше 1000)
        part = f"{random.randint(0, 9999):04d}"
        parts.append(part)
    return "-".join(parts)
