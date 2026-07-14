"""History persistence service."""
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models import History

def record(db: Session, feature: str, prompt: str, response: str) -> None:
    """Store a completed AI interaction."""
    db.add(History(feature=feature, prompt=prompt, response=response))
    db.commit()

def recent(db: Session, query: str = "") -> list[History]:
    """Return matching history in reverse chronological order."""
    statement = select(History).order_by(History.created_at.desc()).limit(100)
    if query:
        statement = select(History).where(History.prompt.ilike(f"%{query}%")).order_by(History.created_at.desc()).limit(100)
    return list(db.scalars(statement))
