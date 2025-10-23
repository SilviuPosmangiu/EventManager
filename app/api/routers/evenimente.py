from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.external.database import get_db
from app.crud.read import get_all_events, get_event_by_id
from app.schemas.evenimente import EvenimenteSchema

router = APIRouter()


@router.get('/events')
def events_list(db: Session = Depends(get_db)):
    return get_all_events(db)


@router.get('/events/{event_id}')
def events_list(event_id: int, db: Session = Depends(get_db)):
    resp = get_event_by_id(db, event_id)
    if resp == None:
        raise HTTPException(status_code=404, detail='Student Not Found')
    return resp


