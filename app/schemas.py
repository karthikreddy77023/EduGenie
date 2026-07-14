"""Request and response contracts."""
from pydantic import BaseModel, Field

class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=5000)

class ConceptRequest(BaseModel):
    topic: str = Field(min_length=2, max_length=300)
    difficulty: str = Field(pattern="^(Beginner|Intermediate|Advanced)$")

class QuizRequest(ConceptRequest):
    count: int = Field(ge=1, le=15)
    question_type: str = Field(pattern="^(MCQ|True/False|Short Answer)$")

class NotesRequest(BaseModel):
    notes: str = Field(min_length=20, max_length=15000)

class RoadmapRequest(BaseModel):
    subject: str = Field(min_length=2, max_length=300)
    current_level: str = Field(min_length=2, max_length=80)
    goal: str = Field(min_length=3, max_length=500)
    study_time: str = Field(min_length=2, max_length=100)

class RecommendationRequest(BaseModel):
    subject: str = Field(min_length=2, max_length=300)
    level: str = Field(min_length=2, max_length=80)
