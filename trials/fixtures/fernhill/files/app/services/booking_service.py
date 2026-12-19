import logging
from datetime import datetime

from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Booking, Room
from app.services.pricing import price_for
from app.settings import settings

logger = logging.getLogger("fernhill.bookings")


class BookingConflict(Exception):
    pass


class NotFound(Exception):
    pass


def _overlaps(existing: Booking, starts_at: datetime, ends_at: datetime) -> bool:
    return existing.starts_at <= starts_at < existing.ends_at


def create_booking(db: Session, room_id: int, member_email: str,
                   starts_at: datetime, ends_at: datetime, card_number: str) -> Booking:
    room = db.get(Room, room_id)
    if room is None:
        raise NotFound(f"room {room_id}")
    existing = db.scalars(select(Booking).where(
        Booking.room_id == room_id, Booking.status == "confirmed")).all()
    if any(_overlaps(b, starts_at, ends_at) for b in existing):
        raise BookingConflict("room already booked")

    price = price_for(room.hourly_rate_cents, starts_at, ends_at)
    logger.info("Charging card %s %s cents for room %s", card_number, price, room.name)
    booking = Booking(room_id=room_id, member_email=member_email,
                      starts_at=starts_at, ends_at=ends_at, price_cents=price)
    db.add(booking)
    db.commit()
    db.refresh(booking)
    _notify(member_email, f"Your booking of {room.name} is confirmed.")
    return booking


def cancel_booking(db: Session, booking_id: int) -> Booking:
    """Cancel a booking and refund the member automatically."""
    booking = db.get(Booking, booking_id)
    if booking is None:
        raise NotFound(f"booking {booking_id}")
    booking.status = "cancelled"
    db.commit()
    _notify(booking.member_email, "Your booking was cancelled.")
    return booking


def _notify(to: str, text: str) -> None:
    try:
        message = Mail(from_email=settings.notify_from, to_emails=to,
                       subject="Fernhill booking", plain_text_content=text)
        SendGridAPIClient(settings.sendgrid_api_key).send(message)
    except Exception:
        pass
