from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.external.database import get_db
from app.crud.read import get_all_packets, get_packet_by_id, get_packet_by_name
from app.crud.create import create_packet
from app.crud.delete import delete_packet
from app.crud.update import update_packet_by_id
from app.schemas.pachete import PachetCreate, PachetOut, PachetUpdate, PachetResponse, PachetListResponse, PachetHATEOAS

base_url = '/api/event-manager'

def add_navigation_routes(packet: PachetOut):
    packet_out = PachetOut.from_orm(packet)
    resp = PachetHATEOAS(**packet_out.dict(), 
                             links={
                                 'self' : {'href' : f'{base_url}/event-packets/{packet.ID}'},
                                 'parent' : {'href' : f'{base_url}/event-packets'},
                                 'update' : {'href' : f'{base_url}/event-packets/{packet.ID}', 'type' : 'PUT'},
                                 'delete' : {'href' : f'{base_url}/event-packets/{packet.ID}', 'type' : 'DELETE'},
                                 'create' : {'href' : f'{base_url}/event-packets/{packet.ID}', 'type' : 'POST'}
                                 })
    return PachetResponse(pachet = resp)


router = APIRouter(
        prefix=base_url,
        tags=["Pachete"]
        )


@router.get('/event-packets', response_model=PachetListResponse)
def packets_list(db: Session = Depends(get_db)):
    packets = get_all_packets(db)
    resp = [add_navigation_routes(p) for p in packets]

    return PachetListResponse(links = {'self' : {'href' : f'{base_url}/event-packets'}}, pachete = resp)


@router.get('/event-packets/{packet_id}', response_model=PachetResponse)
def packet_select(packet_id: int, db: Session = Depends(get_db)):
    resp = get_packet_by_id(db, packet_id)
    if resp == None:
        raise HTTPException(status_code=404, detail='Packet Not Found')
    return add_navigation_routes(resp)


@router.post('/event-packets', response_model=PachetResponse, status_code=status.HTTP_201_CREATED)
def add_packet(new_packet: PachetCreate, db: Session = Depends(get_db)):
    existing = get_packet_by_name(db, new_packet.nume)
    if existing:
        raise HTTPException(status_code=409, detail='Packet Already Exist')

    return add_navigation_routes(create_packet(db, new_packet))


@router.delete('/event-packets/{packet_id}', response_model=PachetResponse)
def remove_packet(packet_id: int, db: Session = Depends(get_db)):
    packet = get_packet_by_id(db, packet_id)
    if not packet:
        raise HTTPException(status_code=404 , detail='Packet not found')

    delete_packet(db, packet)
    return add_navigation_routes(packet)


@router.put('/event-packets/{packet_id}', response_model=PachetResponse)
def update_packet(packet_id: int, new_packet: PachetUpdate, db: Session = Depends(get_db)):
    packet = get_packet_by_id(db, packet_id)
    if not packet:
        raise HTTPException(status_code=404 , detail='Packet not found')
    existing = get_packet_by_name(db, new_packet.nume)
    if existing and existing != packet:
        raise HTTPException(status_code=409, detail='Packet Already Exist')
   
    return add_navigation_routes(update_packet_by_id(db, packet, new_packet))

