from fastapi import APIRouter, Cookie, Depends, HTTPException, status
from sqlalchemy.orm import Session
from events_api.external.database import get_db
from events_api.external.hateoas import add_navigation_routes_ticket
from events_api.external.gprc_client import verify_token
from events_api.crud.read import get_all_tickets, get_ticket_by_code, get_available_tickets, get_event_by_id, get_packet_by_id
from events_api.crud.create import create_ticket
from events_api.crud.delete import delete_ticket
from events_api.crud.update import update_ticket_by_code
from events_api.schemas.bilete import BiletCreate, BiletOut, BiletUpdate, BiletResponse, BiletListResponse, BiletHATEOAS

base_url = '/api/event-manager'

router = APIRouter(
        prefix=base_url,
        tags=["Bilete"]
        )


# @router.get('/tickets', response_model=BiletListResponse)
# def tickets_list(db: Session = Depends(get_db)):
#     if not db:
#         raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
#     tickets = get_all_tickets(db)
#     resp = [add_navigation_routes_ticket(t) for t in tickets]

#     return BiletListResponse(links = {'self' : {'href' : f'{base_url}/tickets'}}, bilete = resp)


@router.get(
        '/tickets/{cod}',
        response_model=BiletResponse,
        summary="Get ticket by code(only for service role)"
        )
def ticket_select(cod: str, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] != 'service':
        raise HTTPException(status_code=403, detail='Insufficient permissions to view tickets')
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    resp = get_ticket_by_code(db, cod)
    if resp == None:
        raise HTTPException(status_code=404, detail='Ticket Not Found')
    return add_navigation_routes_ticket(resp)


# @router.post('/tickets', response_model=BiletResponse, status_code=status.HTTP_201_CREATED)
# def add_ticket(new_ticket: BiletCreate, db:Session = Depends(get_db)):
#     if not db:
#         raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
#     if (new_ticket.EvenimentID != None and new_ticket.PachetID != None) or (new_ticket.EvenimentID == None and new_ticket.PachetID == None):
#         raise HTTPException(status_code=422, detail='Content Not Valid: only one of \'EvenimentID\' or \'PachetID\' should be provided')
#     if new_ticket.EvenimentID != None and get_event_by_id(db, new_ticket.EvenimentID) == None:
#         raise HTTPException(status_code=404, detail='Event Does Not Exist')
#     if new_ticket.PachetID != None and get_packet_by_id(db, new_ticket.PachetID) == None:
#         raise HTTPException(status_code=404, detail='Packet Does Not Exist')
#     if get_available_tickets(db, new_ticket) <= 0:
#         raise HTTPException(status_code=409, detail='No Available Tickets')

#     return add_navigation_routes_ticket(create_ticket(db, new_ticket))


# @router.delete('/tickets/{cod}', response_model=BiletResponse)
# def remove_ticket(cod: str, db: Session = Depends(get_db)):
#     if not db:
#         raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
#     ticket = get_ticket_by_code(db, cod)
#     if not ticket:
#         raise HTTPException(status_code=404, detail='Ticket not found')

#     delete_ticket(db, ticket)
#     return add_navigation_routes_ticket(ticket)


@router.put(
        '/tickets/{cod}',
        response_model=BiletResponse,
        summary="Create a new ticket with a specific code"
        )
def add_ticket(cod: str, new_ticket: BiletUpdate, db: Session = Depends(get_db), access_token: str = Cookie(default=None)):
    current_user = verify_token(access_token)
    if current_user['role'] != 'service':
        raise HTTPException(status_code=403, detail='Insufficient permissions to create tickets')
    if not db:
        raise HTTPException(status_code=502, detail='The server was unable to complete your request. Please try again later.')
    ticket = get_ticket_by_code(db, cod)
    if ticket:
        raise HTTPException(status_code=409, detail='Ticket with this code already exists')
    if (new_ticket.EvenimentID != None and new_ticket.PachetID != None) or (new_ticket.EvenimentID == None and new_ticket.PachetID == None):
        raise HTTPException(status_code=422, detail='Content Not Valid: only one of \'EvenimentID\' or \'PachetID\' should be provided')
    if new_ticket.EvenimentID != None and get_event_by_id(db, new_ticket.EvenimentID) == None:
        raise HTTPException(status_code=404, detail='Event Does Not Exist')
    if new_ticket.PachetID != None and get_packet_by_id(db, new_ticket.PachetID) == None:
        raise HTTPException(status_code=404, detail='Packet Does Not Exist')
    if get_available_tickets(db, new_ticket) <= 0:
        raise HTTPException(status_code=409, detail='No Available Tickets')

    return add_navigation_routes_ticket(create_ticket(db, cod, new_ticket))



