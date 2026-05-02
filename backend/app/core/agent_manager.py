from app.agents.planner_agent import PlannerAgent
from app.agents.research_agent import ResearchAgent
from app.agents.executor_agent import ExecutorAgent
from app.agents.reviewer_agent import ReviewerAgent

class AgentManager:

    def __init__(self):
        self.planner = PlannerAgent()
        self.researcher = ResearchAgent()
        self.executor = ExecutorAgent()
        self.reviewer = ReviewerAgent()

    async def run_workflow(self, user_task: str):

        plan = await self.planner.run(user_task)

        research = await self.researcher.run(plan)

        execution = await self.executor.run(research)

        review = await self.reviewer.run(execution)

        return {
            "plan": plan,
            "research": research,
            "execution": execution,
            "review": review
        }
