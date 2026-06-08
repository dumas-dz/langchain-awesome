"""自定义工具：@tool 装饰器 + Pydantic 输入"""
from langchain.tools import tool
from pydantic import BaseModel, Field

# 1. @tool 装饰器
@tool
def get_weather(city: str) -> str:
    """获取指定城市的天气信息"""
    data = {"北京": "晴天25°C", "上海": "多云22°C"}
    return data.get(city, f"未找到{city}天气")

print(get_weather.invoke("北京"))

# 2. Pydantic 输入模型
class CalcInput(BaseModel):
    expression: str = Field(description="数学表达式")

@tool(args_schema=CalcInput)
def calculate(expression: str) -> str:
    """计算数学表达式"""
    return str(eval(expression))

print(calculate.invoke("100*25+10"))
