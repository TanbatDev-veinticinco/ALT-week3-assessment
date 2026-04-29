from sqlalchemy.orm import Session
from app.models.rsvp import RSVP
from app.models.event import Event


def create_rsvp(db: Session, event_id: int, data):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise ValueError("Event not found")

    rsvp = RSVP(
        name=data.name,
        email=data.email,
        event_id=event_id
    )

    db.add(rsvp)
    db.commit()
    db.refresh(rsvp)

    return rsvp


def get_event_rsvps(db: Session, event_id: int):
    return db.query(RSVP).filter(RSVP.event_id == event_id).all()