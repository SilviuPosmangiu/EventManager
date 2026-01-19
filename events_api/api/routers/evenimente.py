from fastapi import APIRouter, Cookie, Depends, HTTPException, status
from sqlalchemy.orm import Session
from events_api.external.database import get_db
from events_api.external.hateoas import add_navigation_routes_event, add_navigation_routes_packet, add_navigation_routes_ticket
from events_api.external.gprc_client import verify_token
from events_api.crud.read import get_all_events, get_event_by_id, get_event_by_name, get_packets_by_event_id, get_tickets_by_event
from events_api.crud.create import create_event
from events_api.crud.delete import delete_event
from events_api.crud.update import update_event_by_id
from events_api.schemas.evenimente import EvenimentCreate, EvenimentOut, EvenimentUpdate, EvenimentResponse, EvenimentListResponse, EvenimentHATEOAS
from events_api.schemas.pachete import PachetListResponse, PachetHATEOAS
from events_api.schemas.bilete import BiletListResponse


base_url = '/api/event-manager'

router = APIRouter(
        prefix=base_url,
        tags=["Evenimente"]
        )


@router.get(
        '/events',
        response_model=EvenimentListResponse,
        summary="Get list of events"
        )
def events_list(db: Session = Depends(get_db),
                access_token: str = Cookie(default=None),
                location: str | None = None,
                name: str | None = None,
                type: str | None = None):
    if access_token is None:
        current_user = {"role": "guest"}
    else:
        current_user = verify_token(access_token)
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    events = get_all_events(db, location, name, type)
    resp = [add_navigation_routes_event(e, current_user) for e in events]

    return EvenimentListResponse(links = {'self' : {'href' : f'{base_url}/events'}}, evenimente = resp)


@router.get(
        '/events/{event_id}',
        response_model=EvenimentResponse,
        summary="Get event by ID"
        )
def event_select(event_id: int, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    if access_token is None:
        current_user = {"role": "guest"}
    else:
        current_user = verify_token(access_token)
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    resp = get_event_by_id(db, event_id)
    if resp == None:
        raise HTTPException(status_code=404, detail='Event Not Found')
    return add_navigation_routes_event(resp, current_user)


@router.post(
        '/events',
        response_model=EvenimentResponse,
        status_code=status.HTTP_201_CREATED,
        summary="Create a new event"
        )
def add_event(new_event: EvenimentCreate, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user.get("role") not in ["event-owner"]:
        raise HTTPException(status_code=403, detail='Insufficient permissions to create event')
    if current_user.get("role") == "event-owner":
        new_event.ID_OWNER = current_user.get("sub")
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    existing = get_event_by_name(db, new_event.nume)
    if existing:
        raise HTTPException(status_code=409, detail='Event Already Exist')

    return add_navigation_routes_event(create_event(db, new_event), current_user)


@router.delete(
        '/events/{event_id}',
        response_model=EvenimentResponse,
        summary="Delete an event by ID"
        )
def remove_event(event_id: int, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user.get("role") not in ["event-owner"]:
        raise HTTPException(status_code=403, detail='Insufficient permissions to delete event')
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    event = get_event_by_id(db, event_id)
    if not event:
        raise HTTPException(status_code=404 , detail='Event not found')
    if current_user.get("role") == "event-owner" and event.ID_OWNER != current_user.get("sub"):
        raise HTTPException(status_code=403, detail='Insufficient permissions to delete event')
    tickets = get_tickets_by_event(db, event_id)
    if tickets:
        raise HTTPException(status_code=409, detail='Cannot remove events that have sold tickets')
    delete_event(db, event)
    return add_navigation_routes_event(event, current_user)


@router.put(
        '/events/{event_id}',
        response_model=EvenimentResponse,
        summary="Update an event by ID"
        )
def update_event(event_id: int, new_event: EvenimentUpdate, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user.get("role") not in ["event-owner"]:
        raise HTTPException(status_code=403, detail='Insufficient permissions to update event')
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    event = get_event_by_id(db, event_id)
    if not event:
        raise HTTPException(status_code=404 , detail='Event not found')
    if current_user.get("role") == "event-owner" and event.ID_OWNER != current_user.get("sub"):
        raise HTTPException(status_code=403, detail='Insufficient permissions to update event')
    existing = get_event_by_name(db, new_event.nume)
    if existing and existing != event:
        raise HTTPException(status_code=409, detail='Event Already Exist')
    tickets = get_tickets_by_event(db, event_id)
    if len(tickets) > 0 and (new_event.numarLocuri != event.numarLocuri):
        raise HTTPException(status_code=409, detail='Cannot change number of seats for events that have sold tickets')

    return add_navigation_routes_event(update_event_by_id(db, event, new_event), current_user)


#------------------------------------------------------------------------------------------
@router.get(
        '/events/{id}/event-packets',
        response_model=PachetListResponse,
        summary="Get event packets by event ID"
        )
def read_packets_from_event(id: int, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    if not access_token:
        current_user = {"role": "guest"}
    else:
        current_user = verify_token(access_token)
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    event = get_event_by_id(db, id)
    if not event:
        raise HTTPException(status_code=404, detail='Event not found')

    packets = get_packets_by_event_id(db, id)
    resp = [add_navigation_routes_packet(p, current_user) for p in packets]
    return PachetListResponse(links = {'self' : {'href' : f'{base_url}/events/{id}/event-packets'}, 'parent' : {'href' : f'{base_url}/events/{id}'}}, pachete=resp)


#------------------------------------------------------------------------------------------
@router.get(
        '/events/{id}/tickets',
        response_model=BiletListResponse,
        summary="Get tickets by event ID"
        )
def tickets_select_by_event(id: int, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user.get("role") not in ["event-owner"]:
        raise HTTPException(status_code=403, detail='Insufficient permissions to view tickets for this event')
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    event = get_event_by_id(db, id)
    if not event:
        raise HTTPException(status_code=404 , detail='Event not found')
    if current_user.get("role") == "event-owner" and event.ID_OWNER != current_user.get("sub"):
        raise HTTPException(status_code=403, detail='Insufficient permissions to view tickets for this event')
    tickets = get_tickets_by_event(db, id)
    resp = [add_navigation_routes_ticket(t, current_user) for t in tickets]

    return BiletListResponse(links = {'self' : {'href' : f'{base_url}/events/{id}/tickets'}}, bilete = resp)













