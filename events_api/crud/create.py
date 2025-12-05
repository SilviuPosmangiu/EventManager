from sqlalchemy.orm import Session
from events_api.models.evenimente import Evenimente
from events_api.schemas.evenimente import EvenimentCreate
from events_api.models.pachete import Pachete
from events_api.schemas.pachete import PachetCreate
from events_api.models.bilete import Bilete
from events_api.schemas.bilete import BiletCreate
from events_api.models.join_pe import Join_pe
from events_api.schemas.join_pe import JoinCreate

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


def create_ticket(db: Session, cod: str, new_ticket_schema: BiletCreate):
    id_event = new_ticket_schema.EvenimentID
    id_packet = new_ticket_schema.PachetID

    # if id_event is not None:
    #     last = db.query(Bilete).filter(Bilete.EvenimentID == id_event).order_by(Bilete.COD.desc()).first()
    #     if last != None:
    #         last_code = last.COD
    #         num = int(last_code.split('-')[2]) + 1
    #     else:
    #         num = 1
    #     cod = 'BE-' + str(id_event).zfill(3) + '-' + str(num).zfill(6)
    # if id_packet is not None:
    #     last = db.query(Bilete).filter(Bilete.PachetID == id_packet).order_by(Bilete.COD.desc()).first()
    #     if last != None:
    #         last_code = last.COD
    #         num = int(last_code.split('-')[2]) + 1
    #     else:
    #         num = 1
    #     cod = 'BP-' + str(id_packet).zfill(3) + '-' + str(num).zfill(6)

    new_ticket = Bilete(COD = cod, EvenimentID = id_event, PachetID = id_packet)

    db.add(new_ticket)
    db.commit()

    return new_ticket


def create_join_pe(db: Session, new_join_schema: JoinCreate, packet_id: int):
    new_join = Join_pe(EvenimentID = new_join_schema.EvenimentID, PachetID = packet_id)

    db.add(new_join)
    db.commit()

    return new_join
