from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from events_api.external.database import get_db
from events_api.external.hateoas import add_navigation_routes_packet, add_navigation_routes_event, add_navigation_routes_join, add_navigation_routes_ticket
from events_api.crud.read import get_all_packets, get_packet_by_id, get_packet_by_name, get_events_by_packet_id, get_join_by_ids, get_tickets_by_packet
from events_api.crud.create import create_packet, create_join_pe
from events_api.crud.delete import delete_packet
from events_api.crud.update import update_packet_by_id
from events_api.schemas.pachete import PachetCreate, PachetOut, PachetUpdate, PachetResponse, PachetListResponse, PachetHATEOAS
from events_api.schemas.evenimente import EvenimentListResponse, EvenimentHATEOAS
from events_api.schemas.bilete import BiletListResponse
from events_api.schemas.join_pe import JoinCreate, JoinResponse

base_url = '/api/event-manager'

router = APIRouter(
        prefix=base_url,
        tags=["Pachete"]
        )


@router.get('/event-packets', response_model=PachetListResponse)
def packets_list(db: Session = Depends(get_db),
                 page: int | None = None,
                 items_per_page: int | None = None,
                 available_tickets: int | None = None):
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packets = get_all_packets(db, page, items_per_page, available_tickets)
    resp = [add_navigation_routes_packet(p) for p in packets]

    return PachetListResponse(links = {'self' : {'href' : f'{base_url}/event-packets'}}, pachete = resp)


@router.get('/event-packets/{packet_id}', response_model=PachetResponse)
def packet_select(packet_id: int, db: Session = Depends(get_db)):
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    resp = get_packet_by_id(db, packet_id)
    if resp == None:
        raise HTTPException(status_code=404, detail='Packet Not Found')
    return add_navigation_routes_packet(resp)


@router.post('/event-packets', response_model=PachetResponse, status_code=status.HTTP_201_CREATED)
def add_packet(new_packet: PachetCreate, db: Session = Depends(get_db)):
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    existing = get_packet_by_name(db, new_packet.nume)
    if existing:
        raise HTTPException(status_code=409, detail='Packet Already Exist')

    return add_navigation_routes_packet(create_packet(db, new_packet))


@router.delete('/event-packets/{packet_id}', response_model=PachetResponse)
def remove_packet(packet_id: int, db: Session = Depends(get_db)):
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packet = get_packet_by_id(db, packet_id)
    if not packet:
        raise HTTPException(status_code=404 , detail='Packet not found')
    tickets = get_tickets_by_packet(db, packet_id)
    if tickets:
        raise HTTPException(status_code=409, detail='Cannot remove packets that have sold tickets')

    delete_packet(db, packet)
    return add_navigation_routes_packet(packet)


@router.put('/event-packets/{packet_id}', response_model=PachetResponse)
def update_packet(packet_id: int, new_packet: PachetUpdate, db: Session = Depends(get_db)):
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packet = get_packet_by_id(db, packet_id)
    if not packet:
        raise HTTPException(status_code=404 , detail='Packet not found')
    existing = get_packet_by_name(db, new_packet.nume)
    if existing and existing != packet:
        raise HTTPException(status_code=409, detail='Packet Already Exist')
   
    return add_navigation_routes_packet(update_packet_by_id(db, packet, new_packet))


#------------------------------------------------------------------------------------------
@router.get('/event-packets/{id}/events', response_model=EvenimentListResponse)
def read_events_from_packets(id: int, db: Session = Depends(get_db)):
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packet = get_packet_by_id(db, id)
    if not packet:
        raise HTTPException(status_code=404, detail='Packet not found')
    
    events = get_events_by_packet_id(db, id)
    resp = [add_navigation_routes_event(e) for e in events]
    return EvenimentListResponse(links = {'self' : {'href' : f'{base_url}/event-packets/{id}/events'}, 'parent' : {'href' : f'{base_url}/event-pakets/{id}'}}, evenimente=resp)


@router.post('/event-packets/{id}/events', response_model=JoinResponse, status_code=status.HTTP_201_CREATED)
def add_event_to_packet(id: int, data: JoinCreate, db: Session = Depends(get_db)):
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packet = get_packet_by_id(db, id)
    if not packet:
        raise HTTPException(status_code=404, detail='Packet not found')
    existing = get_join_by_ids(db, data.EvenimentID, id)
    if existing:
        raise HTTPException(status_code=409, detail='Event already exist in this packet')
    
    return add_navigation_routes_join(create_join_pe(db, data, id))


@router.delete('/event-packets/{id_p}/events/{id_e}')
def remove_event_from_packet(id_p: int, id_e: int, db: Session = Depends(get_db)):
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    join = get_join_by_ids(db, id_e, id_p)
    if not join:
        raise HTTPException(status_code=404, detail='Packet not found')
    tickets = get_tickets_by_packet(db, id_p)
    if tickets:
        raise HTTPException(status_code=409, detail='Cannot remove events from packets that have sold tickets')

    delete_join(db, join)
    return Response(status_code=204)


#------------------------------------------------------------------------------------------
@router.get('/event-packets/{id}/tickets', response_model=BiletListResponse)
def tickets_select_by_packet(id: int, db: Session = Depends(get_db)):
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packet = get_packet_by_id(db, id)
    if not packet:
        raise HTTPException(status_code=404 , detail='Packet not found')

    tickets = get_tickets_by_packet(db, id)
    resp = [add_navigation_routes_ticket(t) for t in tickets]

    return BiletListResponse(links = {'self' : {'href' : f'{base_url}/event-packets/{id}/tickets'}}, bilete = resp)


