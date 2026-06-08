# LangChain-Awesome 代码集锦

> 基于 LangChain 开发进阶实践 17 章内容，按模块整理的可运行代码示例集。

## 目录结构

```
langchain-awesome/
├── 01_models/              # Models 与 Messages
├── 02_prompts/             # Prompt Templates
├── 03_parsers/             # Output Parsers
├── 04_chains/              # Chains 链式编排
├── 05_document_loaders/    # 文档加载与分割
├── 06_embeddings/          # 向量嵌入
├── 07_vectorstores/        # 向量数据库
├── 08_rag/                 # RAG 系统
├── 09_memory/              # Memory 内存机制
├── 10_tools/               # Tools 工具
├── 11_agents/              # Agent 智能体
├── 12_langgraph/           # LangGraph 状态机
├── 13_callbacks/           # 回调与监控
├── 14_error_handling/      # 错误处理
├── 15_cache/               # 缓存优化
└── requirements.txt        # 依赖清单
```

## 快速开始

```bash
# 1. 创建虚拟环境
python -m venv env
source env/bin/activate  # Mac/Linux

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置 .env
cp .env.example .env
# 编辑 .env 填入 API 密钥

# 4. 运行任意示例
python 01_models/chatmodel_basic.py
```
