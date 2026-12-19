from datetime import datetime

from app.settings import settings

LEGACY_DISCOUNT = 0.85


def price_for(hourly_rate_cents: int, starts_at: datetime, ends_at: datetime) -> int:
    hours = (ends_at - starts_at).total_seconds() / 3600
    price = hourly_rate_cents * hours
    if settings.legacy_pricing:
        price *= LEGACY_DISCOUNT
    if starts_at.hour >= 18:
        price *= 0.5
    return round(price)
