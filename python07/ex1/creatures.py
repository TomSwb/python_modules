
from abc import ABC, abstractmethod
from .capabilities import HealCapability, TransformCapability


class Creature(ABC):
    def __init__(self, name: str, creature_type: str) -> None:
        super().__init__()
        self._name = name
        self._type = creature_type

    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self) -> str:
        return f"{self._name} is a {self._type} type Creature"


class Sproutling(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Sproutling", "Grass")

    def attack(self) -> str:
        return f"{self._name} uses Vine Whip!"

    def heal(self) -> str:
        return f"{self._name} heals itself for a small amount"

class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Bloomelle", "Grass/Fairy")

    def attack(self) -> str:
        return f"{self._name} uses Petal Dance!"

    def heal(self) -> str:
        return f"{self._name} heals itself and others for a large amount"


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Shiftling", "Normal")

    def attack(self) -> str:
        if not self._transformed:
            return f"{self._name} attacks normally."
        return f"{self._name} performs a boosted strike!"

    def transform(self) -> str:
        if self._transformed:
            self._transformed = False
            return f"{self._name} returns to normal."
        self._transformed = True
        return f"{self._name} shifts into a sharper form!"

class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Morphagon", "Normal/Dragon")

    def attack(self) -> str:
        if not self._transformed:
            return f"{self._name} attacks normally."
        return f"{self._name} unleashes a devastating morph strike!"

    def transform(self) -> str:
        if self._transformed:
            self._transformed = False
            return f"{self._name} stabilizes its form."
        self._transformed = True
        return f"{self._name} morphs into a draconic battle form!"
