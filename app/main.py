from fastapi import FastAPI
from app.core.database import Base, engine
from app.v1 import event

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(event.router)

@app.get("/")
def read_root():
    return {"Hello": "World"}