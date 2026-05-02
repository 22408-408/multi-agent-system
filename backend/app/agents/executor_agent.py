from app.agents.base_agent import BaseAgent

class ExecutorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="executor",
            role="执行Agent",
            system_prompt="你负责执行具体任务。"
        )
