"""OutputParser: JSON + Pydantic + 自定义"""
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser, PydanticOutputParser, BaseOutputParser
from pydantic import BaseModel, Field, validator

load_dotenv()

# 1. JsonOutputParser
class UserInfo(BaseModel):
    name: str
    age: int

json_parser = JsonOutputParser(pydantic_object=UserInfo)
print("JSON格式提示:", json_parser.get_format_instructions())

# 2. PydanticOutputParser（带校验）
class OrderInfo(BaseModel):
    order_id: str = Field(description="6位数字订单号")
    amount: float = Field(gt=0, description="金额")

    @validator("order_id")
    def validate_id(cls, v):
        if not v.isdigit() or len(v) != 6:
            raise ValueError("订单号必须6位数字")
        return v

pydantic_parser = PydanticOutputParser(pydantic_object=OrderInfo)
print("Pydantic格式提示:", pydantic_parser.get_format_instructions()[:200])

# 3. 自定义 XML 解析器
import xml.etree.ElementTree as ET

class XMLOutputParser(BaseOutputParser):
    def parse(self, text: str) -> dict:
        root = ET.fromstring(text)
        return {child.tag: child.text for child in root}

    def get_format_instructions(self) -> str:
        return "按XML格式输出：<user><name>名字</name><age>年龄</age></user>"

xml_parser = XMLOutputParser()
result = xml_parser.parse("<user><name>张三</name><age>25</age></user>")
print("XML解析:", result)
