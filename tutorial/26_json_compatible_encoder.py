"""
第 26 章 · JSON Compatible Encoder（JSON 兼容编码器）

官方文档: https://fastapi.tiangolo.com/tutorial/encoder/

概念：请求里拿到的可能是 datetime、UUID、Pydantic 模型等对象，
不能直接存进 JSON 数据库（如 MongoDB、Redis）。
jsonable_encoder() 可以把它们统一转换成 JSON 兼容的数据
（dict / list / str / int ...）。

  * 你通常不需要直接用它 —— FastAPI 内部在序列化响应时已经做了
  * 但当你需要"先转换再存储/再塞进别的东西"时很有用

运行：
  uv run fastapi dev tutorial/26_json_compatible_encoder.py

试着访问：
  curl -X POST http://127.0.0.1:8000/items/ \
    -H "Content-Type: application/json" \
    -d '{"title": "Foo", "timestamp": "2023-01-01T12:00:00", "size": 3.5}'
  -> 响应里每个字段都是 JSON 兼容的纯数据，没有 datetime 对象
"""

from datetime import UTC, datetime
from typing import Annotated

from fastapi import Body, FastAPI
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    title: str
    timestamp: datetime
    size: float


@app.post("/items/")
async def create_item(item: Annotated[Item, Body()]):
    # jsonable_encoder 把 datetime 等对象转成 JSON 兼容的纯数据
    json_compatible_item_data = jsonable_encoder(item)
    print(json_compatible_item_data)  # {'title': 'Foo', 'timestamp': ..., 'size': 3.5}
    # 现在这个 dict 可以直接存进数据库/Redis 了
    return json_compatible_item_data


@app.get("/items/json")
async def read_json():
    # 演示：一个含 datetime 和 Pydantic 模型的复杂对象
    data = {
        "when": datetime.now(UTC),
        "item": Item(title="Bar", timestamp=datetime.now(UTC), size=1.5),
    }
    return jsonable_encoder(data)
