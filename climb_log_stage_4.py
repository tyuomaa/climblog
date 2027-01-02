# === Stage 4: Редактирование записей ===
# Project: ClimbLog
import uuid
import datetime


ALLOWED_ROUTE_FIELDS = (
    "name",
    "category",
    "length",
    "date",
)

VALID_CATEGORIES = (
    "5a",
    "5b",
    "5c",
    "5d",
    "6a",
    "6b",
    "6c",
    "6d",
    "7a",
    "7b",
    "7c",
    "7d",
    "8a",
    "8b",
    "8c",
    "8d",
    "9a",
    "9b",
    "9c",
    "9d",
    "9a+",
    "9b+",
    "9c+",
    "9d+",
    "10a",
    "10b",
    "10c",
    "10d",
    "10a+",
    "10b+",
    "10c+",
    "10d+",
    "11a",
    "11b",
    "11c",
    "11d",
    "11a+",
    "11b+",
    "11c+",
    "11d+",
    "12a",
    "12b",
    "12c",
    "12d",
    "12a+",
    "12b+",
    "12c+",
    "12d+",
)

VALID_LENGTH_UNITS = ("m", "ft")


class EditRouteError(Exception):
    """Исключение при некорректном редактировании маршрута."""


def _validate_category(category):
    if category not in VALID_CATEGORIES:
        raise EditRouteError(
            f"Недопустимая категория: '{category}'. "
            f"Допустимы: {', '.join(VALID_CATEGORIES)}."
        )


def _validate_length(value):
    if value is None:
        return None
    if isinstance(value, str):
        parts = value.split()
        if len(parts) != 2:
            raise EditRouteError(
                f"Некорректная длина: '{value}'. "
                f"Формат: 'число единица' (например, '15 m')."
            )
        try:
            amount = float(parts[0])
        except ValueError:
            raise EditRouteError(
                f"Некорректная длина: '{value}'. Число должно быть числом."
            )
        if amount <= 0:
            raise EditRouteError(
                f"Некорректная длина: '{value}'. Длина должна быть больше нуля."
            )
        unit = parts[1].strip().lower()
        if unit not in VALID_LENGTH_UNITS:
            raise EditRouteError(
                f"Недопустимая единица длины в '{value}'. "
                f"Допустимы: {', '.join(VALID_LENGTH_UNITS)}."
            )
        return f"{amount:g} {unit}"
    if isinstance(value, (int, float)):
        if value <= 0:
            raise EditRouteError(
                f"Некорректная длина: '{value}'. Длина должна быть больше нуля."
            )
        return f"{value:g} m"
    raise EditRouteError(
        f"Некорректная длина: '{value}'. Ожидается строка вида 'число единица' или число."
    )


def _validate_date(value):
    if value is None:
        return None
    if isinstance(value, str):
        try:
            datetime.datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            raise EditRouteError(
                f"Некорректная дата: '{value}'. Формат: 'YYYY-MM-DD'."
            )
    if isinstance(value, datetime.datetime):
        return value.strftime("%Y-%m-%d")
    raise EditRouteError(
        f"Некорректная дата: '{value}'. Ожидается строка 'YYYY-MM-DD' или datetime."
    )


def edit_route(route, changes):
    """Редактирует маршрут по идентификатору, меняя только допустимые поля.

    route: объект маршрута с атрибутом id и полями name, category, length, date.
    changes: словарь с полями для изменения (субмножество ALLOWED_ROUTE_FIELDS).
    Возвращает обновлённый объект route.
    """
    if route.id is None:
        raise EditRouteError("Маршрут не имеет идентификатора для редактирования.")

    unknown_fields = set(changes.keys()) - set(ALLOWED_ROUTE_FIELDS)
    if unknown_fields:
        raise EditRouteError(
            f"Недопустимые поля для редактирования: {', '.join(sorted(unknown_fields))}. "
            f"Допустимы: {', '.join(ALLOWED_ROUTE_FIELDS)}."
        )

    for field in ALLOWED_ROUTE_FIELDS:
        if field in changes:
            if field == "name":
                if not isinstance(changes[field], str) or not changes[field].strip():
                    raise EditRouteError("Название маршрута не может быть пустым.")
                route.name = changes[field].strip()
            elif field == "category":
                _validate_category(changes[field])
                route.category = changes[field]
            elif field == "length":
                route.length = _validate_length(changes[field])
            elif field == "date":
                route.date = _validate_date(changes[field])

    return route


def generate_route_id():
    """Генерирует уникальный идентификатор маршрута."""
    return str(uuid.uuid4())


def default_new_route():
    """Создаёт новый маршрут с начальными значениями полей."""
    return {
        "id": generate_route_id(),
        "name": "",
        "category": None,
        "length": None,
        "date": None,
    }
