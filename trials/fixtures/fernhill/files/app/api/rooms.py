from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Room

router = APIRouter(prefix="/api/rooms", tags=["rooms"])


def _as_dict(room: Room) -> dict:
    return {"id": room.id, "name": room.name, "capacity": room.capacity,
            "hourly_rate_cents": room.hourly_rate_cents}


@router.get("")
def list_rooms(db: Session = Depends(get_db)):
    return [_as_dict(r) for r in db.query(Room).order_by(Room.name).all()]


@router.post("", status_code=201)
def create_room(payload: dict, db: Session = Depends(get_db)):
    room = Room(name=payload["name"], capacity=payload["capacity"],
                hourly_rate_cents=payload["hourly_rate_cents"])
    db.add(room)
    db.commit()
    db.refresh(room)
    return _as_dict(room)


@router.get("/search")
def search_rooms(q: str, db: Session = Depends(get_db)):
    rows = db.execute(text(f"SELECT id, name, capacity FROM rooms WHERE name LIKE '%{q}%'"))
    return [{"id": r.id, "name": r.name, "capacity": r.capacity} for r in rows]
