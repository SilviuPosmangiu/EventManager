from sqlalchemy.orm import Session
from app.models.evenimente import Evenimente


def delete_event(db: Session, event: Evenimente):
    db.delete(event)
    db.commit()
