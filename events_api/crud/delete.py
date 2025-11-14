from sqlalchemy.orm import Session
from events_api.models.evenimente import Evenimente
from events_api.models.pachete import Pachete
from events_api.models.bilete import Bilete
from events_api.models.join_pe import Join_pe

def delete_event(db: Session, event: Evenimente):
    db.delete(event)
    db.commit()


def delete_packet(db: Session, packet: Pachete):
    db.delete(packet)
    db.commit()


def delete_ticket(db: Session, ticket: Bilete):
    db.delete(ticket)
    db.commit()


def delete_join(db: Session, join: Join_pe):
    db.delete(join)
    db.commit()
