# === Stage 2: Проверка полей ===
# Project: ClimbLog
import datetime

ROUTE_NAME = "название"
ROUTE_CATEGORY = "категория"
ROUTE_LENGTH = "длина"
ROUTE_DATE = "дата"


def normalize_date(value):
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, datetime.date):
        return value
    value = value.strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d.%m.%Y", "%m/%d/%Y", "%Y/%m/%d"):
        try:
            return datetime.datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    raise ValueError("Неверный формат даты: ожидается YYYY-MM-DD")


def normalize_length(value):
    value = value.strip()
    try:
        length = float(value)
    except ValueError:
        raise ValueError("Длина должна быть числом в метрах")
    if length <= 0:
        raise ValueError("Длина должна быть положительным числом")
    return length


def normalize_category(value):
    value = value.strip()
    if not value:
        raise ValueError("Категория маршрута не может быть пустой")
    return value


def normalize_route_name(value):
    value = value.strip()
    if not value:
        raise ValueError("Название маршрута не может быть пустым")
    if len(value) > 100:
        raise ValueError("Название маршрута не может превышать 100 символов")
    return value


def validate_route(name, category, length, date):
    errors = []

    try:
        normalized_name = normalize_route_name(name)
    except ValueError as exc:
        errors.append(str(exc))

    try:
        normalized_category = normalize_category(category)
    except ValueError as exc:
        errors.append(str(exc))

    try:
        normalized_length = normalize_length(length)
    except ValueError as exc:
        errors.append(str(exc))

    try:
        normalized_date = normalize_date(date)
    except ValueError as exc:
        errors.append(str(exc))

    if errors:
        message = "Маршрут: "
        for idx, error in enumerate(errors, start=1):
            message += f"Ошибка {idx}: {error}; "
        message = message.rstrip("; ")
        return None, message

    return {
        "name": normalized_name,
        "category": normalized_category,
        "length": normalized_length,
        "date": normalized_date,
    }, None
