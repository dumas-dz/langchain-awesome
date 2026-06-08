"""LCEL 链式编排：基础链、多步骤链、带预处理"""
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.5)

# 1. 基础 LCEL 链
chain = ChatPromptTemplate.from_template("用一句话介绍{topic}") | llm | StrOutputParser()
print("基础链:", chain.invoke({"topic": "LangChain"}))

# 2. 多步骤链（翻译→总结→情感）
translate = ChatPromptTemplate.from_template("翻译为中文：{text}") | llm | StrOutputParser()
summary = ChatPromptTemplate.from_template("总结不超过20字：{text}") | llm | StrOutputParser()
sentiment = ChatPromptTemplate.from_template("情感分析（正面/负面/中性）：{text}") | llm | StrOutputParser()

full_chain = translate | (lambda x: {"text": x}) | summary | (lambda x: {"text": x}) | sentiment
print("多步骤:", full_chain.invoke({"text": "LangChain is amazing for building LLM apps."}))

# 3. 带预处理的链
preprocess = lambda x: {"text": x["raw"].strip().lower()}
chain_with_preprocess = preprocess | ChatPromptTemplate.from_template("总结：{text}") | llm | StrOutputParser()
print("预处理链:", chain_with_preprocess.invoke({"raw": "  LangChain IS great.  "}))
