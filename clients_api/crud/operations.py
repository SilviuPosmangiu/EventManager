import requests
from clients_api.models.client import Client
from pydantic import EmailStr
from typing import Optional, List
from bson import ObjectId


async def get_client_by_id(client_id: str):
    try:
        client = await Client.get(ObjectId(client_id))
        return client
    except Exception:
        return None

async def get_client_by_email(client_email: str):
    print(client_email)
    client = await Client.find_one(Client.email == client_email)
    return client

def get_client_full_tickets(client: Client):
    tickets_full = []
    for ticket in client.bilete:
        t = requests.get(f'https://localhost:8443/api/event-manager/tickets/{ticket}', verify=False)
        if t.status_code == 200:
            data = t.json()
            eventid = data.get('bilet').get('EvenimentID')
            packetid = data.get('bilet').get('PachetID')
            if eventid:
                event = requests.get(f'https://localhost:8443/api/event-manager/events/{eventid}', verify=False)
                if event.status_code == 200:
                    tickets_full.append({'ticket': data, 'event': event.json()})
            elif packetid:
                packet = requests.get(f'https://localhost:8443/api/event-manager/event-packets/{packetid}', verify=False)
                if packet.status_code == 200:
                    tickets_full.append({'ticket': data, 'packet': packet.json()})
        else:
            continue
    return tickets_full