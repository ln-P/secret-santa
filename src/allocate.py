import pandas as pd
import random
from typing import List, Optional, Dict, Tuple

from src.models.person import Person, Allocations
from src.participants import load_participants

def find_allocation(people: List[Person], seed: Optional[int] = 123, max_tries: int = 10000) -> List[Allocations]:
    rng = random.Random(seed)
    for _ in range(max_tries):
        perm = people[:]  # recipients
        rng.shuffle(perm)
        ok = True
        for giver, recipient in zip(people, perm):
            if giver.name == recipient.name:
                ok = False
                break
    return [
        Allocations(
            giver=giver,
            recipient=recipient
        ) for giver, recipient in zip(people, perm)
    ]

def allocate(people: List[Person], seed: Optional[int] = 123, max_tries: int = 10000) -> List[Allocations]:
    allocations = find_allocation(people, seed, max_tries)
    if allocations is None:
        raise RuntimeError("Failed to find a valid assignment. Try again.")
    else:
        df = pd.DataFrame([
            {
                "giver": allocation.giver.name,
                "recipient": allocation.recipient.name,
            }
            for allocation in allocations
        ])
        df.to_csv("allocations.csv", index=False, encoding="utf-8")
        return allocations

if __name__ == "__main__":
    people = load_participants("participants.csv")
    # print(allocate(people))
    for giver, recipient in allocate(people):
        print(f"{giver[1].name} -> {recipient[1].name}")
        # send_message(giver, recipient, "You are assigned to the secret santa!")