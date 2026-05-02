from typing import TypedDict
from langgraph.graph import StateGraph, END

class AgentState(TypedDict):
    task: str
    plan: str
    research: str
    execution: str
    review: str

def planner_node(state):
    state["plan"] = f"计划: {state['task']}"
    return state

def research_node(state):
    state["research"] = f"研究: {state['plan']}"
    return state

def execute_node(state):
    state["execution"] = f"执行: {state['research']}"
    return state

def review_node(state):
    state["review"] = f"审核: {state['execution']}"
    return state

builder = StateGraph(AgentState)

builder.add_node("planner", planner_node)
builder.add_node("research", research_node)
builder.add_node("execute", execute_node)
builder.add_node("review", review_node)

builder.set_entry_point("planner")

builder.add_edge("planner", "research")
builder.add_edge("research", "execute")
builder.add_edge("execute", "review")
builder.add_edge("review", END)

workflow = builder.compile()
