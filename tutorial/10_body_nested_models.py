"""
第 9 章 · Body 嵌套模型（Body - Nested Models）

官方文档: https://fastapi.tiangolo.com/tutorial/body-nested-models/

概念：Pydantic 模型可以任意嵌套，字段类型可以是另一个模型、
list / set / dict 等容器类型。FastAPI 自动完成转换、校验和文档。

运行：
  uv run fastapi dev tutorial/09_nested_models.py

试着发送（POST /offers/）：
  curl -X POST http://127.0.0.1:8000/offers/ \
    -H "Content-Type: application/json" \
    -d '{
      "name": "Summer sale",
      "price": 100.0,
      "items": [
        {"name": "Foo", "price": 42.0,
         "images": [{"url": "https://example.com/1.jpg", "name": "img1"}]}
      ]
    }'

其他可试：
  POST /lists/  -> body 顶层就是数组
    -d '[{"name": "Foo", "price": 42.0}]'
  POST /weights/ -> 任意 dict：key 是 int（字符串会被转成 int），value 是 float
    -d '{"1": 2.5, "2": 3.5}'
"""

from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl

app = FastAPI()


# 子模型：嵌套在别的模型里
class Image(BaseModel):
    # HttpUrl 会自动校验 url 格式（比 str 更严格）
    url: HttpUrl
    name: str


# 列表字段 + 子模型列表 + set
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
    tags: set[str] = set()          # set：自动去重
    images: list[Image] | None = None  # 子模型列表


# 三层嵌套：Offer -> list[Item] -> list[Image]
class Offer(BaseModel):
    name: str
    description: str | None = None
    price: float
    items: list[Item]


@app.post("/offers/")
async def create_offer(offer: Offer):
    return offer


# 顶层就是数组
@app.post("/lists/")
async def create_list(items: list[Item]):
    return items


# 任意 dict：int key + float value
# JSON 只支持字符串 key，但 Pydantic 会自动把 "1" 转成 int 并校验
@app.post("/weights/")
async def create_weights(weights: dict[int, float]):
    return weights
