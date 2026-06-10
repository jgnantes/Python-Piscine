from elements import create_water, create_fire
from alchemy.elements import create_air, create_earth


def healing_potion() -> str:
    """Brews a healing potion with earth and air"""
    return f"Healing potion brewed with {create_earth()} and {create_air()}"


def strength_potion() -> str:
    """Brews a strength potion with fire and water"""
    return f"Strength potion brewed with {create_fire()} and {create_water()}"
