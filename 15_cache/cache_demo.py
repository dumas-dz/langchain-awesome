"""缓存：InMemory + SQLite"""
from dotenv import load_dotenv
from langchain.globals import set_llm_cache
from langchain_community.cache import InMemoryCache, SQLiteCache
from langchain_openai import ChatOpenAI

load_dotenv()

# InMemory 缓存
set_llm_cache(InMemoryCache())
llm = ChatOpenAI(model="gpt-3.5-turbo")

# 第一次调用（慢）
r1 = llm.invoke("LangChain是什么？")
# 第二次调用（从缓存读取，快）
r2 = llm.invoke("LangChain是什么？")
print(r2.content)

# SQLite 持久化缓存
set_llm_cache(SQLiteCache(database_path=".langchain.db"))
