from app.agents.base_agent import BaseAgent

class ReviewerAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="reviewer",
            role="审核Agent",
            system_prompt="你负责审核输出质量。"
        )
