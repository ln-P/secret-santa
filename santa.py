from dotenv import load_dotenv
import os
from twilio.rest import Client

from src.participants import load_participants
from src.allocate import allocate
from src.message import build_message
from src.sms import send_message

load_dotenv()
account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
auth_token = os.environ.get("TWILIO_AUTH_TOKEN")
client = Client(account_sid, auth_token)

def main(dry_run: bool = True):
    people = load_participants("participants.csv")
    allocations = allocate(people)
    for allocation in allocations:
        giver = allocation.giver
        recipient = allocation.recipient
        print(
            f"================================================" +
            f"{giver.name} -> {recipient.name}" +
            f"================================================" +
            "\n" +
            f"{build_message(giver, recipient)}" +
            "\n")
        if not dry_run:
            send_message(client,
                os.environ.get("TWILO_SERVICE_SID"),
                giver,
                build_message(giver, recipient))

if __name__ == "__main__":
    main(dry_run=False)
