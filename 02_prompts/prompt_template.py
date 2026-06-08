"""PromptTemplate 三种创建方式 + ChatPromptTemplate"""
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, FewShotPromptTemplate

load_dotenv()

# 方式1: from_template（推荐）
p1 = PromptTemplate.from_template("为{product}写一句宣传语，突出{feature}优势")
print("方式1:", p1.format(product="LangChain教程", feature="实战导向"))

# 方式2: 构造函数
p2 = PromptTemplate(template="问题：{question}\n要求：{requirement}", variables=["question", "requirement"])
print("方式2:", p2.format(question="什么是AI？", requirement="不超过3句"))

# ChatPromptTemplate
chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是{role}，回答简洁"),
    ("human", "{question}")
])
messages = chat_prompt.format_messages(role="LangChain助手", question="什么是Chain？")
print("Chat:", messages)

# Few-shot
examples = [
    {"input": "我很喜欢", "output": "正面"},
    {"input": "质量很差", "output": "负面"},
]
few_shot = FewShotPromptTemplate(
    examples=examples,
    example_prompt=PromptTemplate.from_template("输入：{input} → {output}"),
    prefix="情感分类：",
    suffix="输入：{user_input} →",
    input_variables=["user_input"]
)
print("Few-shot:", few_shot.format(user_input="一般般"))
