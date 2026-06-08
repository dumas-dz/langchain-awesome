"""文档加载 + 文本分割"""
from langchain_community.document_loaders import TextLoader, PyPDFLoader, CSVLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter, CharacterTextSplitter

# 1. TextLoader
loader = TextLoader("README.md", encoding="utf-8")
docs = loader.load()
print(f"加载{len(docs)}个文档, 内容前100字: {docs[0].page_content[:100]}")

# 2. RecursiveCharacterTextSplitter（推荐）
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500, chunk_overlap=50,
    separators=["\n\n", "\n", "。", ".", " ", ""]
)
chunks = splitter.split_documents(docs)
print(f"分割为{len(chunks)}个块")

# 3. 批量加载目录
dir_loader = DirectoryLoader("./", glob="**/*.md", loader_cls=TextLoader)
all_docs = dir_loader.load()
print(f"目录加载{len(all_docs)}个文件")
