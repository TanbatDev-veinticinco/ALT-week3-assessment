from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class RSVP(Base):
    __tablename__ = "rsvps"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)

    event_id = Column(Integer, ForeignKey("events.id"))

    event = relationship("Event", back_populates="rsvps")