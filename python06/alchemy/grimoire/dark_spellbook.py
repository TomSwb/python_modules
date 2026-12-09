
from .dark_validator import validate_ingredients as valid_ing


def dark_spell_allowed_ingredients() -> list[str]:
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    validation = valid_ing(ingredients)
    if validation.endswith("- VALID"):
        return (f"Spell recorded: {spell_name} "
                f"({validation})")
    else:
        return (f"Spell rejected: {spell_name} "
                f"({validation})")
