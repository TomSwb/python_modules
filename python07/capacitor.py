#!/usr/bin/env python3

import ex1


def healing_factory_testing(factory: ex1.HealingCreatureFactory) -> None:
    print("Testing Creature with healing capability base:")
    print(" base:")
    creature = factory.create_base()
    print(creature.describe())
    print(creature.attack())
    print(creature.heal())
    print(" evolved:")
    creature = factory.create_evolved()
    print(creature.describe())
    print(creature.attack())
    print(f"{creature.heal()}\n")


def transform_factory_testing(factory: ex1.TransformCreatureFactory) -> None:
    print("Testing Creature with transform capability base:")
    print(" base:")
    creature = factory.create_base()
    print(creature.describe())
    print(creature.attack())
    print(creature.transform())
    print(creature.attack())
    print(creature.transform())
    print(" evolved:")
    creature = factory.create_evolved()
    print(creature.describe())
    print(creature.attack())
    print(creature.transform())
    print(creature.attack())
    print(f"{creature.transform()}\n")


if __name__ == "__main__":
    healing_factory_testing(ex1.HealingCreatureFactory())
    transform_factory_testing(ex1.TransformCreatureFactory())
