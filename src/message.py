from src.models.person import Person
from typing import Optional

def build_message(giver: Person, recipient: Person):
    wishlist = "\n".join(recipient.wishlist) if recipient.wishlist else ""
    wl_line = f"\nLista życzeń: {wishlist}" if wishlist else "\nLista życzeń: (nie podano), więc możesz kupić niespodziankę!"
    body = (
        f"Cześć {giver.name},\n\n"
        f"W tym roku jesteś Tajemniczym Mikołajem dla {recipient.name}! 🎁🎄 \n{wl_line}\n"
        f"\n— Święty Mikołaj 🎅"
    )
    return body

if __name__ == "__main__":
    from src.participants import load_participants
    people = load_participants("participants.csv")
    for giver, recipient in zip(people, people[1:]):   
        print(build_message(giver, recipient))