from fastapi import APIRouter
from app.services.agent_service import run_agent


router = APIRouter()


@router.post("/run")
def run_agent_task(task: str):
    """Trigger an AI agent workflow."""
    result = run_agent(task)
    return {"task": task, "result": result}