"""多模型切换工厂"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.chat_models import ChatDeepSeek, ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

def get_model(model_type, streaming=False):
    if model_type == "openai":
        return ChatOpenAI(model="gpt-3.5-turbo", api_key=os.getenv("OPENAI_API_KEY"), streaming=streaming)
    elif model_type == "deepseek":
        return ChatDeepSeek(model_name="deepseek-chat", api_key=os.getenv("DEEPSEEK_API_KEY"), streaming=streaming)
    elif model_type == "ollama":
        return ChatOllama(model="llama3:8b", streaming=streaming)
    raise ValueError(f"不支持: {model_type}")

for model_type in ["deepseek", "ollama"]:
    try:
        model = get_model(model_type)
        result = model.invoke([HumanMessage(content="你好")])
        print(f"[{model_type}] {result.content[:50]}...")
    except Exception as e:
        print(f"[{model_type}] 失败: {e}")
