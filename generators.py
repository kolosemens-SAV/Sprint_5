import random
import string


def generate_name(length=8):
    """Генерирует имя только из букв (для поля «Имя»)."""
    letters = string.ascii_letters
    return ''.join(random.choice(letters) for _ in range(length))


def generate_email(prefix="ASemenov53230280"):
    """Генерирует уникальный email для поля Email и входа."""
    return f"{prefix}{random.randint(1000, 9999)}@yandex.ru"


def generate_password(length=6):
    """Генерирует пароль заданной длины (по умолчанию 6 символов)."""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))


def generate_credentials():
    """Возвращает (name, email, password)."""
    return generate_name(), generate_email(), generate_password(6)