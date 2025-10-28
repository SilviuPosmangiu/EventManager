from sqlalchemy.orm import Session
from app.models.evenimente import Evenimente
from app.schemas.evenimente import EvenimentCreate

def create_event(db: Session, new_event_schema: EvenimentCreate):
    new_event = Evenimente(**new_event_schema.dict())

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event

