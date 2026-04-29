from pydantic import BaseModel
from typing import Optional, List


class EventOut(BaseModel):
    id: int
    title: str
    description: str
    date: str
    location: str
    flyer_filename: Optional[str]

    class Config:
        from_attributes = True