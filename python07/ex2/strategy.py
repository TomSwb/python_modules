
from abc import ABC, abstractmethod
from ex1.capabilities import HealCapability, TransformCapability


class StrategyError(Exception):
    pass


class BattleStrategy(ABC):

    @abstractmethod
    def is_valid(self) -> bool:
        pass

    @abstractmethod
    def act(self) -> None:
        pass


class NormalStrategy:
    def is_valid(self) -> bool:
        return True

    def act(self) -> None:
        self.attack()


class AgressiveStrategy:
    def is_valid(self) -> bool:
        if isinstance(self, TransformCapability):
            return True
        return False

    def act(self) -> None:
        if not isinstance(self, TransformCapability):
            raise StrategyError(f"Invalid Creature {self.name!r} "
                                "for this aggressive strategy")
        self.transform()
        self.attack()
        self.revert()


class DefensiveStrategy:
    def is_valid(self) -> bool:
        if isinstance(self, HealCapability):
            return True
        return False

    def act(self) -> None:
        if not isinstance(self, HealCapability):
            raise StrategyError(f"Invalid Creature {self.name!r} "
                                "for this defensive strategy")
        self.attack()
        self.heal()
