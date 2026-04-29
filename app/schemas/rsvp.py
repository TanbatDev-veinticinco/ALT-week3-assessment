from pydantic import BaseModel


class RSVPCreate(BaseModel):
    name: str
    email: str


class RSVPOut(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True