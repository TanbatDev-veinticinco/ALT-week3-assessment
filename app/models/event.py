from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.core.database import Base

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    date = Column(String)
    location = Column(String)
    flyer_filename = Column(String, nullable=True)

    rsvps = relationship("RSVP", back_populates="event")