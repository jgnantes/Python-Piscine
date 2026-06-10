def validate_ingredients(ingredients: str) -> str:
    """Validates ingredients"""
    from .light_spellbook import light_spell_allowed_ingredients
    allowed = light_spell_allowed_ingredients()

    tokens = []
    for part in ingredients.split(","):
        tokens.extend(part.strip().lower().split("and"))
    tokens = [t.strip() for t in tokens if t.strip()]

    for token in tokens:
        if token in allowed:
            return "VALID"

    return "INVALID"
