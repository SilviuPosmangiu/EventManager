from sqlalchemy.orm import Session
from app.models.evenimente import Evenimente
from app.models.pachete import Pachete

def get_all_events(db: Session):
    return db.query(Evenimente).all()


def get_event_by_id(db: Session, event_id: int):
    return db.query(Evenimente).filter(Evenimente.ID == event_id).first()


def get_event_by_name(db: Session, event_name: str):
    return db.query(Evenimente).filter(Evenimente.nume == event_name).first()


def get_all_packets(db: Session):
    return db.query(Pachete).all()


def get_packet_by_id(db: Session, packet_id: int):
    return db.query(Pachete).filter(Pachete.ID == packet_id).first()


def get_packet_by_name(db: Session, packet_name: str):
    return db.query(Pachete).filter(Pachete.nume == packet_name).first()
