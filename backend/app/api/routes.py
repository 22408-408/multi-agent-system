from fastapi import APIRouter
from pydantic import BaseModel

from app.core.agent_manager import AgentManager

router = APIRouter()

manager = AgentManager()

class TaskRequest(BaseModel):
    task: str

@router.post("/run")
async def run_agents(req: TaskRequest):
    result = await manager.run_workflow(req.task)
    return result
