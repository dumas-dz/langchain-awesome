"""带 Memory 的对话链"""
from dotenv import load_dotenv
from langchain.chains import ConversationChain
from langchain.memory import ConversationSummaryBufferMemory
from langchain_openai import ChatOpenAI

load_dotenv()
llm = ChatOpenAI(model="gpt-3.5-turbo")
memory = ConversationSummaryBufferMemory(llm=llm, max_token_limit=500)

chain = ConversationChain(llm=llm, memory=memory, verbose=True)

r1 = chain.predict(input="你好，我叫李四，我想学Python")
r2 = chain.predict(input="它和Java有什么区别？")
r3 = chain.predict(input="你还记得我叫什么吗？")
print(r3)
