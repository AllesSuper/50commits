def format_greeting(name: str, uppercase: bool = False) -> str:
    if not name:
        name = "World"
    greeting = f"Hello, {name}!"
    return greeting.upper() if uppercase else greeting
