from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.external.database import get_db
from app.crud.read import get_all_tickets, get_ticket_by_code, get_available_tickets, get_event_by_id, get_packet_by_id
from app.crud.create import create_ticket
from app.crud.delete import delete_ticket
from app.crud.update import update_ticket_by_code
from app.schemas.bilete import BiletCreate, BiletOut, BiletUpdate, BiletResponse, BiletListResponse, BiletHATEOAS

base_url = '/api/event-manager'

router = APIRouter(
        prefix=base_url,
        tags=["Bilete"]
        )


def add_navigation_routes(ticket: BiletOut):
    ticket_out = BiletOut.from_orm(ticket)
    resp = BiletHATEOAS(**ticket_out.dict(), 
                             links={
                                 'self' : {'href' : f'{base_url}/tickets/{ticket.COD}'},
                                 'parent' : {'href' : f'{base_url}/tickets'},
                                 'update' : {'href' : f'{base_url}/tickets/{ticket.COD}', 'type' : 'PUT'},
                                 'delete' : {'href' : f'{base_url}/tickets/{ticket.COD}', 'type' : 'DELETE'},
                                 'create' : {'href' : f'{base_url}/tickets/{ticket.COD}', 'type' : 'POST'}
                                 })
    return BiletResponse(bilet = resp)




@router.get('/tickets', response_model=BiletListResponse)
def tickets_list(db: Session = Depends(get_db)):
    tickets = get_all_tickets(db)
    resp = [add_navigation_routes(t) for t in tickets]

    return BiletListResponse(links = {'self' : {'href' : f'{base_url}/tickets'}}, bilete = resp)


@router.get('/tickets/{cod}', response_model=BiletResponse)
def ticket_select(cod: str, db: Session = Depends(get_db)):
    resp = get_ticket_by_code(db, cod)
    if resp == None:
        raise HTTPException(status_code=404, detail='Ticket Not Found')
    return add_navigation_routes(resp)


@router.post('/tickets', response_model=BiletResponse, status_code=status.HTTP_201_CREATED)
def add_ticket(new_ticket: BiletCreate, db:Session = Depends(get_db)):
    if (new_ticket.EvenimentID != None and new_ticket.PachetID != None) or (new_ticket.EvenimentID == None and new_ticket.PachetID == None):
        raise HTTPException(status_code=422, detail='Content Not Valid: only one of \'EvenimentID\' or \'PachetID\' should be provided')
    if new_ticket.EvenimentID != None and get_event_by_id(db, new_ticket.EvenimentID) == None:
        raise HTTPException(status_code=404, detail='Event Does Not Exist')
    if new_ticket.PachetID != None and get_packet_by_id(db, new_ticket.PachetID) == None:
        raise HTTPException(status_code=404, detail='Packet Does Not Exist')
    if get_available_tickets(db, new_ticket) <= 0:
        raise HTTPException(status_code=409, detail='No Available Tickets')

    return add_navigation_routes(create_ticket(db, new_ticket))


@router.delete('/tickets/{cod}', response_model=BiletResponse)
def remove_ticket(cod: str, db: Session = Depends(get_db)):
    ticket = get_ticket_by_code(db, cod)
    if not ticket:
        raise HTTPException(status_code=404, detail='Ticket not found')

    delete_ticket(db, ticket)
    return add_navigation_routes(ticket)


@router.put('/tickets/{cod}', response_model=BiletResponse)
def update_ticket(cod: str, new_ticket: BiletUpdate, db: Session = Depends(get_db)):
    ticket = get_ticket_by_code(db, cod)
    if not ticket:
        raise HTTPException(status_code=404, detail='Ticket Not Found')
    if (new_ticket.EvenimentID != None and new_ticket.PachetID != None) or (new_ticket.EvenimentID == None and new_ticket.PachetID == None):
        raise HTTPException(status_code=422, detail='Content Not Valid: only one of \'EvenimentID\' or \'PachetID\' should be provided')
    if new_ticket.EvenimentID != None and get_event_by_id(db, new_ticket.EvenimentID) == None:
        raise HTTPException(status_code=404, detail='Event Does Not Exist')
    if new_ticket.PachetID != None and get_packet_by_id(db, new_ticket.PachetID) == None:
        raise HTTPException(status_code=404, detail='Packet Does Not Exist')
    if get_available_tickets(db, new_ticket) <= 0:
        raise HTTPException(status_code=409, detail='No Available Tickets')

    return add_navigation_routes(update_ticket_by_code(db, ticket, new_ticket))






