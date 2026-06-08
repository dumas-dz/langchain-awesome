"""向量嵌入：OpenAI + HuggingFace + 相似度计算"""
import numpy as np
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.embeddings import HuggingFaceEmbeddings

load_dotenv()

# 1. OpenAI Embeddings
openai_emb = OpenAIEmbeddings()
vec = openai_emb.embed_query("LangChain是什么？")
print(f"OpenAI维度: {len(vec)}")

# 2. HuggingFace Embeddings（本地）
hf_emb = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
texts = ["苹果", "香蕉", "汽车", "轿车"]
vectors = hf_emb.embed_documents(texts)

# 3. 余弦相似度
def cosine_sim(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

print(f"苹果 vs 香蕉: {cosine_sim(vectors[0], vectors[1]):.4f}")
print(f"苹果 vs 汽车: {cosine_sim(vectors[0], vectors[2]):.4f}")
