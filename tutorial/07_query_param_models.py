"""
第 7 章 · Query Parameter Models（查询参数模型）

官方文档: https://fastapi.tiangolo.com/tutorial/query-param-models/

概念：如果有一组相关的查询参数，可以把它们放进一个 Pydantic 模型里声明。
  * 好处：模型可以在多处复用，还能一次性声明所有参数的校验和元数据
  * 用法：声明模型后，用 Annotated[Model, Query()] 作为参数
  * FastAPI 会从请求的 query 里提取每个字段，拼装成你定义的模型对象
  * （此功能自 FastAPI 0.115.0 起支持）

进阶：用 model_config = ConfigDict(extra="forbid") 禁止额外字段，
客户端如果多传了没声明的查询参数会收到 422 错误。

运行：
  uv run fastapi dev tutorial/07_query_param_models.py

试着访问：
  * GET http://127.0.0.1:8000/items/                 -> 默认值 limit=100 offset=0
  * GET http://127.0.0.1:8000/items/?limit=50&offset=5&order=desc -> 自定义
  * GET http://127.0.0.1:8000/items/?limit=0         -> 422！limit 必须 > 0
  * GET http://127.0.0.1:8000/items/?limit=200       -> 422！limit 必须 <= 100
  * GET http://127.0.0.1:8000/items/?order=bad       -> 422！order 只能是 asc/desc
  * GET http://127.0.0.1:8000/items/?tool=plumbus    -> 422！extra 字段被禁止
"""

from typing import Annotated, Literal

from fastapi import FastAPI, Query
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()


# 1. 普通查询参数模型：limit/offset/order 三个相关参数
class FilterParams(BaseModel):
    # 用 Field 给模型字段加校验，和请求体模型完全一样
    limit: int = Field(default=100, gt=0, le=100)
    offset: int = Field(default=0, ge=0)
    order: Literal["asc", "desc"] = "asc"


@app.get("/items/")
async def read_items(filters: Annotated[FilterParams, Query()]):
    return filters


# 2. 禁止额外字段的模型
class StrictFilterParams(BaseModel):
    model_config = ConfigDict(extra="forbid")  # 不许有多余的查询参数

    limit: int = Field(default=100, gt=0, le=100)
    offset: int = 0


@app.get("/items/strict")
async def read_items_strict(filters: Annotated[StrictFilterParams, Query()]):
    return filters
