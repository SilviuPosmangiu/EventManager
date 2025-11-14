from sqlalchemy.orm import Session
from events_api.models.evenimente import Evenimente
from events_api.schemas.evenimente import EvenimentUpdate
from events_api.models.pachete import Pachete
from events_api.schemas.pachete import PachetUpdate
from events_api.models.bilete import Bilete
from events_api.schemas.bilete import BiletUpdate

def update_event_by_id(db: Session, old_event: Evenimente, new_event: EvenimentUpdate):
    old_event.ID_OWNER = new_event.ID_OWNER
    old_event.nume = new_event.nume
    old_event.locatie = new_event.locatie
    old_event.tip = new_event.tip
    old_event.descriere = new_event.descriere
    old_event.numarLocuri = new_event.numarLocuri

    db.commit()
    db.refresh(old_event)

    return old_event


def update_packet_by_id(db: Session, old_packet: Pachete, new_packet: PachetUpdate):
    old_packet.ID_OWNER = new_packet.ID_OWNER
    old_packet.nume = new_packet.nume
    old_packet.locatie = new_packet.locatie
    old_packet.descriere = new_packet.descriere
    old_packet.numarLocuri = new_packet.numarLocuri

    db.commit()
    db.refresh(old_packet)

    return old_packet


def update_ticket_by_code(db: Session, old_ticket: Bilete, new_ticket: BiletUpdate):
    old_ticket.EvenimentID = new_ticket.EvenimentID
    old_ticket.PachetID = new_ticket.PachetID

    db.commit()
    db.refresh(old_ticket)

    return old_ticket
