"""ChatModel 基础：同步、流式、异步调用"""
import asyncio
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)

# 1. 同步调用
messages = [SystemMessage(content="你是AI助手"), HumanMessage(content="LangChain是什么？")]
response = llm.invoke(messages)
print("同步:", response.content)

# 2. 流式输出
print("流式:", end=" ")
for chunk in llm.stream([HumanMessage(content="用一句话介绍Python")]):
    print(chunk.content, end="", flush=True)
print()

# 3. 异步调用
async def async_call():
    result = await llm.ainvoke([HumanMessage(content="什么是LLM？")])
    print("异步:", result.content)
asyncio.run(async_call())
