"""Fallback 回退 + 自动重试"""
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

primary = ChatOpenAI(model="gpt-4", timeout=3)
fallback = ChatOpenAI(model="gpt-3.5-turbo")

# 自动重试 + Fallback
llm = primary.with_retry(stop_after_attempt=2).with_fallbacks([fallback])
result = llm.invoke("Hello!")
print(result.content)
