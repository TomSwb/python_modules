
from .dark_spellbook import dark_spell_allowed_ingredients as allow_ing


def validate_ingredients(ingredients: str) -> str:
    if any(ing in ingredients.lower() for ing in allow_ing()):
        return f"{ingredients} - VALID"
    else:
        return f"{ingredients} - INVALID"
