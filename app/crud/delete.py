from sqlalchemy.orm import Session
from app.models.evenimente import Evenimente
from app.models.pachete import Pachete
from app.models.bilete import Bilete

def delete_event(db: Session, event: Evenimente):
    db.delete(event)
    db.commit()


def delete_packet(db: Session, packet: Pachete):
    db.delete(packet)
    db.commit()


def delete_ticket(db: Session, ticket: Bilete):
    db.delete(ticket)
    db.commit()
