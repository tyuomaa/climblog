# === Stage 3: Хранилище в памяти ===
# Project: ClimbLog
memory_store.py

from datetime import date


class Route:
    def __init__(self, identifier, name, category, length, attempt_date):
        self.identifier = identifier
        self.name = name
        self.category = category
        self.length = length
        self.attempt_date = attempt_date


class InMemoryRouteStore:
    def __init__(self):
        self._routes = {}

    def add_route(self, route):
        self._routes[route.identifier] = route
        return route

    def get_route(self, identifier):
        return self._routes.get(identifier)

    def list_routes(self):
        return list(self._routes.values())


def parse_category(category_str):
    try:
        return int(category_str)
    except (ValueError, TypeError):
        return category_str


def generate_identifier(existing_routes):
    return len(existing_routes) + 1


def create_sample_routes():
    store = InMemoryRouteStore()
    store.add_route(Route(
        identifier=1,
        name="Синус",
        category=parse_category("4a"),
        length=12,
        attempt_date=date(2024, 1, 15)
    ))
    store.add_route(Route(
        identifier=2,
        name="Полёт мыслей",
        category=parse_category("4b"),
        length=15,
        attempt_date=date(2024, 2, 20)
    ))
    return store


def main():
    store = create_sample_routes()
    for route in store.list_routes():
        print(route.name, route.category, route.length)

    fetched = store.get_route(1)
    if fetched:
        print(fetched.name)


if __name__ == "__main__":
    main()
