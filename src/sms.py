from twilio.rest import Client
from src.models.person import Person
from src.participants import load_participants
from src.message import build_message

def send_message(twilio_client:Client, twilio_from:str, to_person:Person, message:str):
    print("Sending message to", to_person.name)
    message = twilio_client.messages.create(
        to=to_person.telephone,
        from_=twilio_from,
        body=message,
    )

if __name__ == "__main__":
    from dotenv import load_dotenv
    import os
    from twilio.rest import Client

    load_dotenv()
    account_sid = os.environ.get("TWILIO_ACCOUNT_SID")
    auth_token = os.environ.get("TWILIO_AUTH_TOKEN")
    twilio_from = os.environ.get("TWILO_SERVICE_SID")
    client = Client(account_sid, auth_token)

    people = load_participants("participants.csv")
    print(build_message(people[-1], people[-1]))
    # send_message(client,
    #     twilio_from,
    #     people[-1],
    #     build_message(people[-1], people[0]))
