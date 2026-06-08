"""Chroma 向量数据库：增删改查 + 元数据过滤 + MMR"""
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# 1. 创建并添加文档
texts = ["LangChain是LLM框架", "Chroma是向量数据库", "Python是编程语言", "LangChain支持RAG"]
metadatas = [{"topic": "框架"}, {"topic": "数据库"}, {"topic": "编程"}, {"topic": "RAG"}]
db = Chroma.from_texts(texts, embeddings, metadatas=metadatas, persist_directory="./test_chroma")

# 2. 相似性检索
results = db.similarity_search("大模型开发工具", k=2)
for r in results:
    print(f"检索: {r.page_content} | 元数据: {r.metadata}")

# 3. 元数据过滤
filtered = db.similarity_search("框架", k=2, filter={"topic": "框架"})
print(f"过滤: {[r.page_content for r in filtered]}")

# 4. MMR（多样性检索）
mmr = db.max_marginal_relevance_search("LangChain", k=2, lambda_mult=0.5)
print(f"MMR: {[r.page_content for r in mmr]}")
