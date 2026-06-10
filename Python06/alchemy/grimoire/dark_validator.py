import dark_spellbook as dark


def validate_ingredients(ingredients: str) -> str:
    """Validates ingredients"""
    allowed = dark.dark_spell_allowed_ingredients()
    if ingredients.lower() in [item.lower() for item in allowed]:
        return "VALID"
    return "INVALID"
