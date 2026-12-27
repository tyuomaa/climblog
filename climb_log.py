# === Stage 1: Каркас модуля ===
# Project: ClimbLog
from dataclasses import dataclass, field


@dataclass
class Route:
    name: str
    category: str
    length: float
    date: str


def create_demo_routes() -> list[Route]:
    return [
        Route("Wallnut", "5.9", 15.0, "2024-01-15"),
        Route("The Crux", "5.11a", 20.0, "2024-02-03"),
        Route("Over the Edge", "5.12c", 25.0, "2024-03-22"),
    ]


def main() -> None:
    routes = create_demo_routes()
    print("ClimbLog — журнал скалолазания")
    print(f"Демо-записей: {len(routes)}")
    for route in routes:
        print(f"  {route.name} [{route.category}] {route.length} м ({route.date})")


if __name__ == "__main__":
    main()
