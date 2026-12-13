
from abc import ABC, abstractmethod
from .creatures import Creature, Sproutling, Bloomelle, Shiftling, Morphagon


class CreatureFactory(ABC):
    def __init__(self) -> None:
        super().__init__()

    @abstractmethod
    def create_base(self) -> Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        pass


class HealingCreatureFactory(CreatureFactory):

    def create_base(self) -> Sproutling:
        return self.Sproutling()

    def create_evolved(self) -> Bloomelle:
        return self.Bloomelle()


class TransformCreatureFactory(CreatureFactory):

    def create_base(self) -> Shiftling:
        return self.Shiftling()

    def create_evolved(self) -> Morphagon:
        return self.Morphagon()

