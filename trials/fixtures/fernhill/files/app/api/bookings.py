from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Booking
from app.services import booking_service
from app.utils.helpers import parse_dt

router = APIRouter(prefix="/api/bookings", tags=["bookings"])


def _as_dict(b: Booking) -> dict:
    return {"id": b.id, "room_id": b.room_id, "member_email": b.member_email,
            "starts_at": b.starts_at.isoformat(), "ends_at": b.ends_at.isoformat(),
            "status": b.status, "price_cents": b.price_cents}


@router.get("")
def list_bookings(db: Session = Depends(get_db)):
    return [_as_dict(b) for b in db.query(Booking).order_by(Booking.starts_at).all()]


@router.post("", status_code=201)
def create_booking(payload: dict, db: Session = Depends(get_db)):
    try:
        booking = booking_service.create_booking(
            db, payload["room_id"], payload["member_email"],
            parse_dt(payload["starts_at"]), parse_dt(payload["ends_at"]),
            payload.get("card_number", ""))
    except booking_service.NotFound as e:
        raise HTTPException(404, str(e))
    except booking_service.BookingConflict as e:
        raise HTTPException(409, str(e))
    return _as_dict(booking)


@router.post("/{booking_id}/cancel")
def cancel_booking(booking_id: int, db: Session = Depends(get_db)):
    try:
        return _as_dict(booking_service.cancel_booking(db, booking_id))
    except booking_service.NotFound as e:
        raise HTTPException(404, str(e))
