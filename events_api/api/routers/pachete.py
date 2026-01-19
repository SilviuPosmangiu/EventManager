from fastapi import APIRouter, Cookie, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session
from events_api.external.database import get_db
from events_api.external.hateoas import add_navigation_routes_packet, add_navigation_routes_event, add_navigation_routes_join, add_navigation_routes_ticket
from events_api.external.gprc_client import verify_token
from events_api.crud.read import get_all_packets, get_packet_by_id, get_packet_by_name, get_events_by_packet_id, get_join_by_ids, get_tickets_by_packet
from events_api.crud.create import create_packet, create_join_pe
from events_api.crud.delete import delete_join, delete_packet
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


@router.get(
        '/event-packets',
        response_model=PachetListResponse,
        summary="Get list of event packets"      
        )
def packets_list(db: Session = Depends(get_db),
                 page: int | None = None,
                 items_per_page: int | None = None,
                 available_tickets: int | None = None,
                 access_token: str = Cookie(default=None)):
    if access_token is None:
        current_user = {"role": "guest"}
    else:
        current_user = verify_token(access_token)
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packets = get_all_packets(db, page, items_per_page, available_tickets)
    resp = [add_navigation_routes_packet(p, current_user) for p in packets]
    return PachetListResponse(links = {'self' : {'href' : f'{base_url}/event-packets'}}, pachete = resp)


@router.get(
        '/event-packets/{packet_id}',
        response_model=PachetResponse,
        summary="Get event packet by ID"
        )
def packet_select(packet_id: int, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    if access_token is None:
        current_user = {"role": "guest"}
    else:
        current_user = verify_token(access_token)
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    resp = get_packet_by_id(db, packet_id)
    if resp == None:
        raise HTTPException(status_code=404, detail='Packet Not Found')
    return add_navigation_routes_packet(resp, current_user)


@router.post(
        '/event-packets',
        response_model=PachetResponse,
        status_code=status.HTTP_201_CREATED,
        summary="Create a new event packet"
        )
def add_packet(new_packet: PachetCreate, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] not in ['event-owner']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to create event packets')
    if current_user['role'] == 'event-owner':
        new_packet.ID_OWNER = current_user['sub']
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    existing = get_packet_by_name(db, new_packet.nume)
    if existing:
        raise HTTPException(status_code=409, detail='Packet Already Exist')

    return add_navigation_routes_packet(create_packet(db, new_packet), current_user)


@router.delete(
        '/event-packets/{packet_id}',
        response_model=PachetResponse,
        summary="Delete an event packet by ID"
        )
def remove_packet(packet_id: int, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] != 'event-owner':
        raise HTTPException(status_code=403, detail='Insufficient permissions to delete event packets')
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packet = get_packet_by_id(db, packet_id)
    if not packet:
        raise HTTPException(status_code=404 , detail='Packet not found')
    if packet.ID_OWNER != current_user['sub']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to delete event packets')
    tickets = get_tickets_by_packet(db, packet_id)
    if tickets:
        raise HTTPException(status_code=409, detail='Cannot remove packets that have sold tickets')

    delete_packet(db, packet)
    return add_navigation_routes_packet(packet, current_user)


@router.put(
        '/event-packets/{packet_id}',
        response_model=PachetResponse,
        summary="Update an event packet by ID"
        )
def update_packet(packet_id: int, new_packet: PachetUpdate, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] != 'event-owner':
        raise HTTPException(status_code=403, detail='Insufficient permissions to update event packets')
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packet = get_packet_by_id(db, packet_id)
    if not packet:
        raise HTTPException(status_code=404 , detail='Packet not found')
    if packet.ID_OWNER != current_user['sub']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to update event packets')
    existing = get_packet_by_name(db, new_packet.nume)
    if existing and existing != packet:
        raise HTTPException(status_code=409, detail='Packet Already Exist')
    tickets = get_tickets_by_packet(db, packet_id)
    if len(tickets) > 0 and (new_packet.numarLocuri != packet.numarLocuri):
        raise HTTPException(status_code=409, detail='Cannot change number of seats for packets that have sold tickets')
   
    return add_navigation_routes_packet(update_packet_by_id(db, packet, new_packet), current_user)


#------------------------------------------------------------------------------------------
@router.get(
        '/event-packets/{id}/events',
        response_model=EvenimentListResponse,
        summary="Get list of events from a packet"
        )
def read_events_from_packets(id: int, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    if access_token is None:
        current_user = {"role": "guest"}
    else:
        current_user = verify_token(access_token)
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packet = get_packet_by_id(db, id)
    if not packet:
        raise HTTPException(status_code=404, detail='Packet not found')
    
    events = get_events_by_packet_id(db, id)
    resp = [add_navigation_routes_event(e, current_user) for e in events]
    return EvenimentListResponse(links = {'self' : {'href' : f'{base_url}/event-packets/{id}/events'}, 'parent' : {'href' : f'{base_url}/event-pakets/{id}'}}, evenimente=resp)


@router.post(
        '/event-packets/{id}/events',
        response_model=JoinResponse,
        status_code=status.HTTP_201_CREATED,
        summary="Add an event to a packet"
        )
def add_event_to_packet(id: int, data: JoinCreate, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] != 'event-owner':
        raise HTTPException(status_code=403, detail='Insufficient permissions to add events to packets')
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packet = get_packet_by_id(db, id)
    if not packet:
        raise HTTPException(status_code=404, detail='Packet not found')
    if packet.ID_OWNER != current_user['sub']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to add events to this packet')
    existing = get_join_by_ids(db, data.EvenimentID, id)
    if existing:
        raise HTTPException(status_code=409, detail='Event already exist in this packet')
    
    return add_navigation_routes_join(create_join_pe(db, data, id))


@router.delete(
        '/event-packets/{id_p}/events/{id_e}',
        summary="Remove an event from a packet"
        )
def remove_event_from_packet(id_p: int, id_e: int, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] != 'event-owner':
        raise HTTPException(status_code=403, detail='Insufficient permissions to remove events from packets')
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packet = get_packet_by_id(db, id_p)
    if not packet:
        raise HTTPException(status_code=404, detail='Packet not found')
    if packet.ID_OWNER != current_user['sub']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to remove events from this packet')
    join = get_join_by_ids(db, id_e, id_p)
    if not join:
        raise HTTPException(status_code=404, detail='Packet not found')
    tickets = get_tickets_by_packet(db, id_p)
    if tickets:
        raise HTTPException(status_code=409, detail='Cannot remove events from packets that have sold tickets')

    delete_join(db, join)
    return Response(status_code=204)


#------------------------------------------------------------------------------------------
@router.get(
        '/event-packets/{id}/tickets',
        response_model=BiletListResponse,
        summary="Get list of tickets from a packet"
        )
def tickets_select_by_packet(id: int, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] not in ['event-owner']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to view tickets for this packet')
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    packet = get_packet_by_id(db, id)
    if not packet:
        raise HTTPException(status_code=404 , detail='Packet not found')
    if packet.ID_OWNER != current_user['sub']:
        raise HTTPException(status_code=403, detail='Insufficient permissions to view tickets for this packet')

    tickets = get_tickets_by_packet(db, id)
    resp = [add_navigation_routes_ticket(t, current_user) for t in tickets]

    return BiletListResponse(links = {'self' : {'href' : f'{base_url}/event-packets/{id}/tickets'}}, bilete = resp)


