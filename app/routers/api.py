"""Educational assistant API routes."""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.config import get_settings
from app.database import get_db
from app.models import History, QuizResult
from app.schemas import AskRequest, ConceptRequest, QuizRequest, NotesRequest, RoadmapRequest, RecommendationRequest
from app.services.gemini import GeminiService
from app.services.history import record, recent
from app.services.prompts import build_prompt

router = APIRouter(prefix="/api", tags=["learning"])

def execute(feature: str, detail: str, db: Session) -> dict[str, str]:
    """Generate and persist a learning response."""
    prompt = build_prompt(feature, detail)
    try:
        result = GeminiService(get_settings()).generate(prompt)
    except ValueError as exc:
        raise HTTPException(503, str(exc)) from exc
    except Exception as exc:
        raise HTTPException(502, "The AI service is temporarily unavailable. Please retry shortly.") from exc
    record(db, feature, detail, result)
    return {"content": result}

@router.post("/ask")
def ask(payload: AskRequest, db: Session = Depends(get_db)):
    return execute("Answer the student's question with: Detailed Answer, Simple Explanation, Additional Facts, and Examples", payload.question, db)

@router.post("/concept")
def concept(payload: ConceptRequest, db: Session = Depends(get_db)):
    return execute("Explain this concept at " + payload.difficulty + " level with Explanation, Real-world Example, Analogy, and Important Notes", payload.topic, db)

@router.post("/quiz")
def quiz(payload: QuizRequest, db: Session = Depends(get_db)):
    return execute("Generate " + str(payload.count) + " " + payload.question_type + " questions at " + payload.difficulty + " level. Include an answer key and concise feedback after every question", payload.topic, db)

@router.post("/notes")
def notes(payload: NotesRequest, db: Session = Depends(get_db)):
    return execute("Summarise these notes using Summary, Bullet Points, Keywords, Important Concepts, and Exam Tips", payload.notes, db)

@router.post("/roadmap")
def roadmap(payload: RoadmapRequest, db: Session = Depends(get_db)):
    detail = f"Subject: {payload.subject}; current level: {payload.current_level}; goal: {payload.goal}; available study time: {payload.study_time}. Create Daily Plan, Weekly Plan, Resources, Milestones, Estimated Completion Time."
    return execute("Create a personalised learning roadmap", detail, db)

@router.post("/recommendations")
def recommendations(payload: RecommendationRequest, db: Session = Depends(get_db)):
    return execute("Recommend books, official websites, courses, reputable YouTube channels, and practice platforms for level " + payload.level, payload.subject, db)

@router.get("/history")
def history(query: str = Query(default="", max_length=200), db: Session = Depends(get_db)):
    return [{"id": item.id, "feature": item.feature, "prompt": item.prompt, "created_at": item.created_at.isoformat()} for item in recent(db, query)]

@router.delete("/history/{item_id}")
def delete_history(item_id: int, db: Session = Depends(get_db)):
    item = db.get(History, item_id)
    if not item: raise HTTPException(404, "History item not found")
    db.delete(item); db.commit()
    return {"deleted": True}

@router.delete("/history")
def clear_history(db: Session = Depends(get_db)):
    db.query(History).delete(); db.commit()
    return {"deleted": True}

@router.get("/settings")
def settings():
    return {"gemini_configured": bool(get_settings().gemini_api_key), "model": get_settings().gemini_model}

@router.post("/quiz-results")
def quiz_result(topic: str, score: int, total: int, db: Session = Depends(get_db)):
    if total < 1 or score < 0 or score > total: raise HTTPException(422, "Invalid score")
    db.add(QuizResult(topic=topic[:180], score=score, total=total)); db.commit()
    return {"saved": True}
