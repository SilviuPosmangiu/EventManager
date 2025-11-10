from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.external.database import get_db
from app.external.hateoas import add_navigation_routes_packet
from app.crud.read import get_all_packets, get_packet_by_id, get_packet_by_name
from app.crud.create import create_packet
from app.crud.delete import delete_packet
from app.crud.update import update_packet_by_id
from app.schemas.pachete import PachetCreate, PachetOut, PachetUpdate, PachetResponse, PachetListResponse, PachetHATEOAS
from app.schemas.evenimente import EvenimentListResponse, EvenimentHATEOAS
from app.schemas.join_pe import JoinCreate, JoinOut, JoinHATEOAS, JoinResponse

base_url = '/api/event-manager'

router = APIRouter(
        prefix=base_url,
        tags=["Pachete"]
        )


@router.get('/event-packets', response_model=PachetListResponse)
def packets_list(db: Session = Depends(get_db)):
    packets = get_all_packets(db)
    resp = [add_navigation_routes_packet(p) for p in packets]

    return PachetListResponse(links = {'self' : {'href' : f'{base_url}/event-packets'}}, pachete = resp)


@router.get('/event-packets/{packet_id}', response_model=PachetResponse)
def packet_select(packet_id: int, db: Session = Depends(get_db)):
    resp = get_packet_by_id(db, packet_id)
    if resp == None:
        raise HTTPException(status_code=404, detail='Packet Not Found')
    return add_navigation_routes_packet(resp)


@router.post('/event-packets', response_model=PachetResponse, status_code=status.HTTP_201_CREATED)
def add_packet(new_packet: PachetCreate, db: Session = Depends(get_db)):
    existing = get_packet_by_name(db, new_packet.nume)
    if existing:
        raise HTTPException(status_code=409, detail='Packet Already Exist')

    return add_navigation_routes_packet(create_packet(db, new_packet))


@router.delete('/event-packets/{packet_id}', response_model=PachetResponse)
def remove_packet(packet_id: int, db: Session = Depends(get_db)):
    packet = get_packet_by_id(db, packet_id)
    if not packet:
        raise HTTPException(status_code=404 , detail='Packet not found')

    delete_packet(db, packet)
    return add_navigation_routes_packet(packet)


@router.put('/event-packets/{packet_id}', response_model=PachetResponse)
def update_packet(packet_id: int, new_packet: PachetUpdate, db: Session = Depends(get_db)):
    packet = get_packet_by_id(db, packet_id)
    if not packet:
        raise HTTPException(status_code=404 , detail='Packet not found')
    existing = get_packet_by_name(db, new_packet.nume)
    if existing and existing != packet:
        raise HTTPException(status_code=409, detail='Packet Already Exist')
   
    return add_navigation_routes_packet(update_packet_by_id(db, packet, new_packet))


@router.get('/event-packets/{id}/events', response_model=EvenimentListResponse)
def read_events_from_packets(id: int, db: Session = Depends(get_db)):
    pass


@router.post('/event-packets/{id}/events') #adauga response_model
def add_event_to_packet(id: int, data: JoinCreate, db: Session = Depends(get_db)):
    pass


@router.delete('/event-packets/{id_p}/events/{id_e}')
def remove_event_from_packet(id_p: int, id_e: int, db: Session = Depends(get_db)):
    pass
