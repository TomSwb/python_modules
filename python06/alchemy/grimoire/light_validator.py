

def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients as allow_ing

    if any(ing in ingredients.lower() for ing in allow_ing()):
        return f"{ingredients} - VALID"
    else:
        return f"{ingredients} - INVALID"
