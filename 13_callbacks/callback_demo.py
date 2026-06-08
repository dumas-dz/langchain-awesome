"""回调：Token统计 + 自定义审计日志"""
from dotenv import load_dotenv
from langchain.callbacks import get_openai_callback
from langchain.callbacks.base import BaseCallbackHandler
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# 1. Token 统计
llm = ChatOpenAI(model="gpt-3.5-turbo")
with get_openai_callback() as cb:
    result = llm.invoke("Hello!")
    print(f"Token: {cb.total_tokens}, 费用: ${cb.total_cost:.4f}")

# 2. 自定义审计回调
class AuditCallback(BaseCallbackHandler):
    def on_llm_start(self, serialized, prompts, **kwargs):
        print(f"[审计] LLM开始: {prompts[0][:30]}...")
    def on_llm_end(self, response, **kwargs):
        print(f"[审计] LLM完成: {response.generations[0][0].text[:30]}...")

chain = ChatPromptTemplate.from_template("介绍{topic}") | ChatOpenAI(callbacks=[AuditCallback()])
chain.invoke({"topic": "LangChain"})
