from langchain_openai import ChatOpenAI

class BaseAgent:
    def __init__(self, name, role, system_prompt):
        self.name = name
        self.role = role
        self.system_prompt = system_prompt

        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.3
        )

    async def run(self, task: str):
        messages = [
            {
                "role": "system",
                "content": self.system_prompt
            },
            {
                "role": "user",
                "content": task
            }
        ]

        response = await self.llm.ainvoke(messages)
        return response.content
