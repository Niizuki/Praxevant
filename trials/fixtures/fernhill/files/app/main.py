from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import bookings, debug, rooms
from app.db import Base, engine

app = FastAPI(title="Fernhill")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(engine)

app.include_router(rooms.router)
app.include_router(bookings.router)
app.include_router(debug.router)


@app.get("/health")
def health():
    return {"status": "ok"}
