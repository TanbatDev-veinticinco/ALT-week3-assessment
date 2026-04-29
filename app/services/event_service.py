import shutil
from fastapi import UploadFile
from sqlalchemy.orm import Session
from app.models.event import Event


def create_event(db: Session, data, flyer: UploadFile = None):
    filename = None

    if flyer:
        filename = flyer.filename
        with open(f"app/uploads/{filename}", "wb") as buffer:
            shutil.copyfileobj(flyer.file, buffer)

    event = Event(
        title=data["title"],
        description=data["description"],
        date=data["date"],
        location=data["location"],
        flyer_filename=filename,
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event


def get_events(db: Session):
    return db.query(Event).all()