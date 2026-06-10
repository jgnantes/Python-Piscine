from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list:
    """Returns allowed ingredients for dark magic"""
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    """Indicates whether a spell is recorded or rejected"""
    valid = validate_ingredients(ingredients)
    if valid == "VALID":
        return f"Spell recorded: {spell_name} ({ingredients} - {valid})"
    return f"Spell rejected: {spell_name} ({ingredients} - {valid}"
