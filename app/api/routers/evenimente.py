from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.external.database import get_db
from app.crud.read import get_all_events, get_event_by_id, get_event_by_name
from app.crud.create import create_event
from app.crud.delete import delete_event
from app.crud.update import update_event_by_id
from app.schemas.evenimente import EvenimentCreate, EvenimentOut, EvenimentUpdate, EvenimentResponse, EvenimentListResponse, EvenimentHATEOAS

base_url = '/api/event-manager'

def add_navigation_routes(event: EvenimentOut):
    event_out = EvenimentOut.from_orm(event)
    resp = EvenimentHATEOAS(**event_out.dict(), 
                             links={
                                 'self' : {'href' : f'{base_url}/events/{event.ID}'},
                                 'parent' : {'href' : f'{base_url}/events'},
                                 'update' : {'href' : f'{base_url}/events/{event.ID}', 'type' : 'PUT'},
                                 'delete' : {'href' : f'{base_url}/events/{event.ID}', 'type' : 'DELETE'},
                                 'create' : {'href' : f'{base_url}/events/{event.ID}', 'type' : 'POST'}
                                 })
    return EvenimentResponse(eveniment = resp)


router = APIRouter(
        prefix=base_url,
        tags=["Evenimente"]
        )


@router.get('/events', response_model=EvenimentListResponse)
def events_list(db: Session = Depends(get_db)):
    events = get_all_events(db)
    resp = [add_navigation_routes(e) for e in events]

    return EvenimentListResponse(links = {'self' : {'href' : f'{base_url}/events'}}, evenimente = resp)


@router.get('/events/{event_id}', response_model=EvenimentResponse)
def event_select(event_id: int, db: Session = Depends(get_db)):
    resp = get_event_by_id(db, event_id)
    if resp == None:
        raise HTTPException(status_code=404, detail='Event Not Found')
    return add_navigation_routes(resp)


@router.post('/events', response_model=EvenimentResponse, status_code=status.HTTP_201_CREATED)
def add_event(new_event: EvenimentCreate, db: Session = Depends(get_db)):
    existing = get_event_by_name(db, new_event.nume)
    if existing:
        raise HTTPException(status_code=409, detail='Event Already Exist')

    return add_navigation_routes(create_event(db, new_event))


@router.delete('/events/{event_id}', response_model=EvenimentResponse)
def remove_event(event_id: int, db: Session = Depends(get_db)):
    event = get_event_by_id(db, event_id)
    if not event:
        raise HTTPException(status_code=404 , detail='Event not found')

    delete_event(db, event)
    return add_navigation_routes(event)


@router.put('/events/{event_id}', response_model=EvenimentResponse)
def update_event(event_id: int, new_event: EvenimentUpdate, db: Session = Depends(get_db)):
    event = get_event_by_id(db, event_id)
    if not event:
        raise HTTPException(status_code=404 , detail='Event not found')
    existing = get_event_by_name(db, new_event.nume)
    if existing and existing != event:
        raise HTTPException(status_code=409, detail='Event Already Exist')

    return add_navigation_routes(update_event_by_id(db, event, new_event))

