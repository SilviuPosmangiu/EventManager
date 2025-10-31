from sqlalchemy.orm import Session
from app.models.evenimente import Evenimente
from app.schemas.evenimente import EvenimentCreate
from app.models.pachete import Pachete
from app.schemas.pachete import PachetCreate

def create_event(db: Session, new_event_schema: EvenimentCreate):
    new_event = Evenimente(**new_event_schema.dict())

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


def create_packet(db: Session, new_packet_schema: PachetCreate):
    new_packet = Pachete(**new_packet_schema.dict())

    db.add(new_packet)
    db.commit()
    db.refresh(new_packet)

    return new_packet

