from app.agents.base_agent import BaseAgent

class PlannerAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="planner",
            role="任务规划",
            system_prompt="你是高级任务规划Agent。负责拆解复杂任务。"
        )
