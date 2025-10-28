from sqlalchemy.orm import Session
from app.models.evenimente import Evenimente
from app.schemas.evenimente import EvenimentUpdate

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
