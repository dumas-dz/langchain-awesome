"""Memory 类型对比：Buffer、Summary、Entity"""
from dotenv import load_dotenv
from langchain.memory import ConversationBufferMemory, ConversationSummaryBufferMemory
from langchain_openai import ChatOpenAI

load_dotenv()
llm = ChatOpenAI(model="gpt-3.5-turbo")

# 1. BufferMemory（完整历史）
buf = ConversationBufferMemory()
buf.save_context({"input": "我叫张三"}, {"output": "你好张三！"})
buf.save_context({"input": "我在学LangChain"}, {"output": "LangChain是好框架"})
print("Buffer:", buf.load_memory_variables({}))

# 2. SummaryBufferMemory（摘要+最近原文，生产推荐）
summary_buf = ConversationSummaryBufferMemory(llm=llm, max_token_limit=200)
summary_buf.save_context({"input": "我叫张三"}, {"output": "你好张三！"})
summary_buf.save_context({"input": "我在学LangChain"}, {"output": "LangChain是好框架"})
print("SummaryBuffer:", summary_buf.load_memory_variables({}))
