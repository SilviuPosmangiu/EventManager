import os
import requests
from sqlalchemy.orm import Session
from sqlalchemy import func
from events_api.models.evenimente import Evenimente
from events_api.models.pachete import Pachete
from events_api.models.bilete import Bilete
from events_api.models.join_pe import Join_pe
from events_api.schemas.bilete import BiletCreate

CLIENTS_API_URL = os.getenv("CLIENTS_API_URL", "clients_api:443")

def get_all_events(db: Session,
                   location: str | None = None,
                   name: str | None = None,
                   type: str | None = None):
    query = db.query(Evenimente)
    
    if location:
        query = query.filter(Evenimente.locatie.like(f'%{location}%'))
    if name:
        query = query.filter(Evenimente.nume.like(f'%{name}%'))
    if type:
        query = query.filter(Evenimente.tip.like(f'%{type}%'))

    return query.all()


def get_event_by_id(db: Session, event_id: int):
    return db.query(Evenimente).filter(Evenimente.ID == event_id).first()


def get_event_by_name(db: Session, event_name: str):
    return db.query(Evenimente).filter(Evenimente.nume == event_name).first()


def get_all_packets(db: Session,
                    page: int | None,
                    items_per_page: int | None,
                    available_tickets: int | None):
    query = db.query(Pachete)

    if available_tickets:
        subquery = (db.query(Bilete.PachetID.label('pachet_id'), func.count(Bilete.COD).label('bilete_vandute')).group_by(Bilete.PachetID).subquery())
        query = query.outerjoin(subquery, Pachete.ID == subquery.c.pachet_id).filter(Pachete.numarLocuri - func.coalesce(subquery.c.bilete_vandute, 0) >= available_tickets)
    if page:
        if not items_per_page:
            items_per_page = 2
        query = query.offset((page - 1) * items_per_page).limit(items_per_page)

    return query.all()


def get_packet_by_id(db: Session, packet_id: int):
    return db.query(Pachete).filter(Pachete.ID == packet_id).first()


def get_packet_by_name(db: Session, packet_name: str):
    return db.query(Pachete).filter(Pachete.nume == packet_name).first()


def get_all_tickets(db: Session):
    return db.query(Bilete).all()


def get_ticket_by_code(db: Session, cod: int):
    return db.query(Bilete).filter(Bilete.COD == cod).first()


def get_available_tickets(db: Session, ticket_type: BiletCreate):
    if ticket_type.EvenimentID is not None:
        nr_bilete = db.query(Evenimente).filter(Evenimente.ID == ticket_type.EvenimentID).first().numarLocuri
        nr_bilete_vandute = db.query(Bilete).filter(Bilete.EvenimentID == ticket_type.EvenimentID).count()
        return nr_bilete - nr_bilete_vandute
    if ticket_type.PachetID is not None:
        nr_bilete = db.query(Pachete).filter(Pachete.ID == ticket_type.PachetID).first().numarLocuri
        nr_bilete_vandute = db.query(Bilete).filter(Bilete.PachetID == ticket_type.PachetID).count()
        return nr_bilete - nr_bilete_vandute


def get_tickets_by_packet(db: Session, id: int):
    return db.query(Bilete).filter(Bilete.PachetID == id).all()


def get_tickets_by_event(db: Session, id: int):
    return db.query(Bilete).filter(Bilete.EvenimentID == id).all()


def get_packets_by_event_id(db: Session, id: int):
    packet_ids = db.query(Join_pe.PachetID).filter(Join_pe.EvenimentID == id).all()
    packet_ids = [pid[0] for pid in packet_ids]
    packets = db.query(Pachete).filter(Pachete.ID.in_(packet_ids)).all()
    return packets


def get_events_by_packet_id(db: Session, id: int):
    event_ids = db.query(Join_pe.EvenimentID).filter(Join_pe.PachetID == id).all()
    event_ids = [eid[0] for eid in event_ids]
    events = db.query(Evenimente).filter(Evenimente.ID.in_(event_ids)).all()
    return events


def get_join_by_ids(db: Session, eid: int, pid: int):
    return db.query(Join_pe).where(Join_pe.EvenimentID == eid, Join_pe.PachetID == pid).first()
