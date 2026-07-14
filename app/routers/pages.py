"""HTML page routes."""
from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/")
def landing(request: Request):
    """Serve the public landing page."""
    return templates.TemplateResponse(request, "index.html")

@router.get("/dashboard")
def dashboard(request: Request):
    """Serve the authenticated-style learning workspace."""
    return templates.TemplateResponse(request, "dashboard.html")
