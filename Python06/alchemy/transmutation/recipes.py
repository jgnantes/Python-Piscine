import elements
from ..elements import create_air
from ..potions import strength_potion


def lead_to_gold() -> str:
    """Uses air, fire and a strength potion to
    conconct a mix that turns lead into gold"""
    recipe: str = "Recipe transmuting Lead to Gold: brew "
    recipe += f"{create_air()} and "
    recipe += f"{strength_potion()} mixed with "
    recipe += f"{elements.create_fire()}"
    return recipe
