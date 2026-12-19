"""Small things that did not fit anywhere else."""
import re
from datetime import datetime


def format_money(cents: int) -> str:
    return f"€{cents / 100:.2f}"


def parse_dt(value: str) -> datetime:
    return datetime.fromisoformat(value)


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def mask_email(email: str) -> str:
    name, _, domain = email.partition("@")
    return f"{name[:1]}***@{domain}"
