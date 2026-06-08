"""ReAct Agent：自动选择工具完成任务"""
from dotenv import load_dotenv
from langchain.agents import initialize_agent, AgentType
from langchain.tools import tool
from langchain_openai import ChatOpenAI

load_dotenv()

@tool
def search(query: str) -> str:
    """搜索信息"""
    return f"搜索结果：{query}的相关信息..."

@tool
def calculate(expression: str) -> str:
    """计算数学表达式"""
    return str(eval(expression))

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
agent = initialize_agent(
    tools=[search, calculate], llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    max_iterations=5, verbose=True
)

result = agent.run("100乘以25等于多少？")
print(result)
