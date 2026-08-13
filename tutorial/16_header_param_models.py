"""
第 16 章 · Header Parameter Models（Header 参数模型）

官方文档: https://fastapi.tiangolo.com/tutorial/header-param-models/

概念：一组相关的 Header 也可以放进 Pydantic 模型，用 Annotated[Model, Header()] 声明。
  * 模型字段的默认转换规则依然生效：字段名里的 _ 自动转成 -（如 x_token -> X-Token）
  * 模型级无法设置 convert_underscores=False（那是 Header() 参数的选项），
    如果确实需要，可以在 Header() 里关掉
  * model_config = ConfigDict(extra="forbid") 拒绝多余 Header
  * （自 FastAPI 0.115.0 起支持）

运行：
  uv run fastapi dev tutorial/16_header_param_models.py

试着访问：
  curl http://127.0.0.1:8000/items/ -H "Host: example.com" -H "X-Token: abc"
  curl http://127.0.0.1:8000/items/                    -> 默认值
  curl http://127.0.0.1:8000/items/ -H "Undeclared: 1" -> 422！extra 被禁止
"""

from typing import Annotated

from fastapi import FastAPI, Header
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()


class CommonHeaders(BaseModel):
    # 字段 host -> 匹配 Host 头；x_token -> 匹配 X-Token 头（下划线转连字符）
    host: str = Field(examples=["example.com"])
    x_token: str = Field(examples=["abc123"])
    model_config = ConfigDict(extra="forbid")  # 拒绝未声明的 header


@app.get("/items/")
async def read_items(headers: Annotated[CommonHeaders, Header()]):
    return headers
