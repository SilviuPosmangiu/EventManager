from sqlalchemy.orm import Session
from app.models.evenimente import Evenimente

def get_all_events(db: Session):
    return db.query(Evenimente).all()


def get_event_by_id(db: Session, event_id: int):
    return db.query(Evenimente).filter(Evenimente.ID == event_id).first()


def get_event_by_name(db: Session, event_name: str):
    return db.query(Evenimente).filter(Evenimente.nume == event_name).first()
