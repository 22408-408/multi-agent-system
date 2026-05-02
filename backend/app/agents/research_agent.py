from app.agents.base_agent import BaseAgent

class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="researcher",
            role="信息研究",
            system_prompt="你是信息研究专家。负责搜索、分析、总结。"
        )
