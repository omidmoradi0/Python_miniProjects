
import random


choices = ['goat', 'car', 'goat']

import random

def monty_hall(change_picked) -> int:
    """Simulate one Monty Hall trial with explicit host reveal.

    Steps:
    1. Randomly assign prizes behind 3 doors (using `choices` list).
    2. Contestant picks one door.
    3. Host reveals one other door that has a goat (never the contestant's pick).
    4. If change_picked is True the contestant switches to the remaining closed door.
    5. Return 1 for car (win) or 0 for goat (loss).
    """

    # Use the module-level `choices` list but randomize order to avoid bias
    doors = choices[:]  # copy
    random.shuffle(doors)

    # contestant's initial pick index
    pick_idx = random.randrange(3)

    # host opens a door that is not the picked one and has a goat
    host_options = [i for i in range(3) if i != pick_idx and doors[i] == 'goat']
    host_open = random.choice(host_options)

    if change_picked:
        # switch to the remaining closed door
        remaining = [i for i in range(3) if i not in (pick_idx, host_open)]
        pick_idx = remaining[0]

    return 1 if doors[pick_idx] == 'car' else 0


if __name__ == "__main__":
    
    trials = 10000000
    wins_no_change = sum(monty_hall(change_picked=False) for _ in range(trials))
    wins_change = sum(monty_hall(change_picked=True) for _ in range(trials))

    print(f"Out of {trials} trials:")
    print(f" - Wins without changing: {wins_no_change} ({wins_no_change / trials:.2%})")
    print(f" - Wins with changing: {wins_change} ({wins_change / trials:.2%})")