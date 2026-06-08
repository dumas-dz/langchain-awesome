"""LangGraph 基础：State + Node + Conditional Edge"""
from typing import TypedDict
from langgraph.graph import StateGraph, END

class State(TypedDict):
    topic: str
    draft: str
    quality: str

def researcher(state: State) -> dict:
    return {"draft": f"关于{state['topic']}的调研报告"}

def reviewer(state: State) -> dict:
    quality = "好" if len(state["draft"]) > 10 else "差"
    return {"quality": quality}

def route(state: State) -> str:
    return "end" if state["quality"] == "好" else "revise"

def reviser(state: State) -> dict:
    return {"draft": state["draft"] + "（已修订）"}

# 构建图
graph = StateGraph(State)
graph.add_node("researcher", researcher)
graph.add_node("reviewer", reviewer)
graph.add_node("reviser", reviser)

graph.set_entry_point("researcher")
graph.add_edge("researcher", "reviewer")
graph.add_conditional_edges("reviewer", route, {"revise": "reviser", "end": END})
graph.add_edge("reviser", "reviewer")

app = graph.compile()
result = app.invoke({"topic": "LangChain", "draft": "", "quality": ""})
print(result)
