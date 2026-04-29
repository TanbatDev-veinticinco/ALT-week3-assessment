from fastapi import APIRouter, Depends, Form, File, UploadFile, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services import event_service, rsvp_service
from app.schemas.event import EventOut
from app.schemas.rsvp import RSVPCreate, RSVPOut

router = APIRouter(prefix="/events", tags=["Events"])


@router.post("/", response_model=EventOut)
def create_event(
    title: str = Form(...),
    description: str = Form(...),
    date: str = Form(...),
    location: str = Form(...),
    flyer: UploadFile = File(None),
    db: Session = Depends(get_db)
):
    data = {
        "title": title,
        "description": description,
        "date": date,
        "location": location,
    }

    return event_service.create_event(db, data, flyer)


@router.get("/", response_model=list[EventOut])
def list_events(db: Session = Depends(get_db)):
    return event_service.get_events(db)


@router.post("/{event_id}/rsvp", response_model=RSVPOut)
def rsvp_event(
    event_id: int,
    name: str = Form(...),
    email: str = Form(...),
    db: Session = Depends(get_db)
):
    try:
        return rsvp_service.create_rsvp(
            db,
            event_id,
            RSVPCreate(name=name, email=email)
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/{event_id}/rsvps", response_model=list[RSVPOut])
def get_rsvps(event_id: int, db: Session = Depends(get_db)):
    return rsvp_service.get_event_rsvps(db, event_id)