#!/usr/bin/env python3

import ex0


def factory_testing(factory: ex0.CreatureFactory) -> None:
    print("Testing factory")
    creature = factory.create_base()
    print(creature.describe())
    print(creature.attack())
    creature = factory.create_evolved()
    print(creature.describe())
    print(f"{creature.attack()}\n")


def fight(factory1: ex0.CreatureFactory,
          factory2: ex0.CreatureFactory) -> None:
    print("Testing battle")
    fire = factory1.create_base()
    water = factory2.create_base()
    print(f"{fire.describe()}\n vs.\n{water.describe()}")
    print(" fight!")
    print(f"{fire.attack()}")
    print(f"{water.attack()}")


if __name__ == "__main__":
    factory_testing(ex0.FlameFactory())
    factory_testing(ex0.AquaFactory())
    fight(ex0.FlameFactory(), ex0.AquaFactory())
