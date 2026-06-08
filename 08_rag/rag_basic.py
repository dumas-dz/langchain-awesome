"""基础 RAG 问答系统"""
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

# 1. 构建向量库
texts = [
    "2023年公司总营收100亿元，同比增长20%",
    "人工智能板块营收50亿元，占总营收50%",
    "云计算板块营收30亿元，同比增长30%",
    "大数据板块营收20亿元，同比增长10%"
]
db = Chroma.from_texts(texts, OpenAIEmbeddings())
retriever = db.as_retriever(search_kwargs={"k": 3})

# 2. 构建 RAG 链
template = """基于以下上下文回答问题，如果没有相关信息请说"不知道"。
上下文：{context}
问题：{question}
"""
prompt = ChatPromptTemplate.from_template(template)

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt | ChatOpenAI(model="gpt-3.5-turbo") | StrOutputParser()
)

# 3. 测试
print(rag_chain.invoke("2023年云计算板块营收多少？"))
