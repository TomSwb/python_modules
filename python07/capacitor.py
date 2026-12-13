#!/usr/bin/env python3

import ex1


def healing_factory_testing(factory: ex1.HealingCreatureFactory) -> None:
    print("Testing Creature with healing capability")
    print(" base:")
    base = factory.create_base()
    print(base.describe())
    print(base.attack())
    print(base.heal())
    print(" evolved:")
    evolved = factory.create_evolved()
    print(evolved.describe())
    print(evolved.attack())
    print(f"{evolved.heal()}\n")


def transform_factory_testing(factory: ex1.TransformCreatureFactory) -> None:
    print("Testing Creature with transform capability")
    print(" base:")
    base = factory.create_base()
    print(base.describe())
    print(base.attack())
    print(base.transform())
    print(base.attack())
    print(base.transform())
    print(" evolved:")
    evolved = factory.create_evolved()
    print(evolved.describe())
    print(evolved.attack())
    print(evolved.transform())
    print(evolved.attack())
    print(f"{evolved.transform()}\n")


if __name__ == "__main__":
    healing_factory_testing(ex1.HealingCreatureFactory())
    transform_factory_testing(ex1.TransformCreatureFactory())
