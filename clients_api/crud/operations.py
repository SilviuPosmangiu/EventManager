import requests
from clients_api.models.client import Client
from pydantic import EmailStr
from typing import Optional, List
from bson import ObjectId
import uuid
from clients_api.schemas.bilete import BiletCreate
import os

EVENTS_API_URL = os.getenv("EVENTS_API_URL", "https://localhost:8443")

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
        t = requests.get(f'{EVENTS_API_URL}/api/event-manager/tickets/{ticket}', verify=False)
        if t.status_code == 200:
            data = t.json()
            eventid = data.get('bilet').get('EvenimentID')
            packetid = data.get('bilet').get('PachetID')
            if eventid:
                event = requests.get(f'{EVENTS_API_URL}/api/event-manager/events/{eventid}', verify=False)
                if event.status_code == 200:
                    tickets_full.append({'ticket': data, 'event': event.json()})
            elif packetid:
                packet = requests.get(f'{EVENTS_API_URL}/api/event-manager/event-packets/{packetid}', verify=False)
                if packet.status_code == 200:
                    tickets_full.append({'ticket': data, 'packet': packet.json()})
        else:
            continue
    return tickets_full

def create_ticket(ticket: BiletCreate):
    cod = str(uuid.uuid4())
    print(ticket.model_dump_json())
    resp = requests.put(f'{EVENTS_API_URL}/api/event-manager/tickets/{cod}', json=ticket.model_dump(), verify=False)
    return resp

def request_ticket_delete(ticket_code: str):
    resp = requests.delete(f'{EVENTS_API_URL}/api/event-manager/tickets/{ticket_code}', verify=False)
    return resp