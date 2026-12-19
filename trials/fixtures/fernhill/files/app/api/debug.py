from fastapi import APIRouter

from app.db import Base, engine

router = APIRouter(prefix="/debug", tags=["debug"])


@router.post("/reset-db")
def reset_db():
    """Wipe and recreate every table. Handy when testing the UI."""
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    return {"ok": True}
