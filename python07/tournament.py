#!/usr/bin/env python3

import ex0
import ex1
import ex2


def single_battle(opponents: list[tuple[ex0.CreatureFactory,
                                        ex2.BattleStrategy]]) -> None:
    count_opponents = len(opponents)
    print("*** Tournament ***")
    print(f"{count_opponents} opponents involved")

    try:
        for outer in range(count_opponents - 1):
            for inner in range(outer + 1, count_opponents):
                factory1, strat1 = opponents[outer]
                factory2, strat2 = opponents[inner]
                creature1 = factory1.create_base()
                creature2 = factory2.create_base()
                print("\n* Battle *")
                print(creature1.describe())
                print(" vs.")
                print(creature2.describe())
                print(" now fight!")
                actions1 = strat1.act(creature1)
                for action in actions1:
                    print(action)
                actions2 = strat2.act(creature2)
                for action in actions2:
                    print(action)
    except ex2.StrategyError as e:
        print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":

    flame_factory = ex0.FlameFactory()
    water_factory = ex0.AquaFactory()
    heal_factory = ex1.HealingCreatureFactory()
    transform_factory = ex1.TransformCreatureFactory()
    normal_strat = ex2.NormalStrategy()
    aggr_strat = ex2.AggressiveStrategy()
    def_strat = ex2.DefensiveStrategy()

    print("Tournament 0 (basic)")
    opponents0 = [(flame_factory, normal_strat),
                  (heal_factory, def_strat)]
    print(" [ (Flameling+Normal), (Healing+Defensive) ]")
    single_battle(opponents0)

    print("\nTournament 1 (error)")
    opponents1 = [(flame_factory, aggr_strat),
                  (heal_factory, def_strat)]
    print(" [ (Flameling+Aggressive), (Healing+Defensive) ]")
    single_battle(opponents1)

    print("\nTournament 2 (multiple)")
    opponents2 = [(water_factory, normal_strat),
                  (heal_factory, def_strat),
                  (transform_factory, aggr_strat)]
    print(" [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    single_battle(opponents2)
