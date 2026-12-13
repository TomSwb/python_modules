
from abc import ABC, abstractmethod
from ex0 import CreatureFactory
from ex0.creatures import Creature


class HealCapability(ABC):

    @abstractmethod
    def heal(self) -> str:
        pass


class TransformCapability(ABC):
    def __init__(self) -> None:
        super().__init__()
        self._transformed = False

    @abstractmethod
    def transform(self) -> str:
        pass


class HealingCreatureFactory(CreatureFactory):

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

    def create_base(self) -> Sproutling:
        return Sproutling()

    def create_evolved(self) -> Bloomelle:
        return Bloomelle()


class TransformCreatureFactory(CreatureFactory):

    class Shiftling(Creature, HealCapability):
        def __init__(self) -> None:
            super().__init__("Shiftling", "Normal")

        def attack(self) -> str:
            if self._transformed:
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
            if self._transformed:
                return f"{self._name} attacks normally."
            return f"{self._name} unleashes a devastating morph strike!"

        def transform(self) -> str:
            if self._transformed:
                self._transformed = False
                return f"{self._name} stabilizes its form."
            self._transformed = True
            return f"{self._name} morph into a draconic battle form!"

    def create_base(self) -> Shiftling:
        return Shiftling()

    def create_evolved(self) -> Morphagon:
        return Morphagon()
