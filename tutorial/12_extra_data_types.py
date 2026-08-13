"""
第 12 章 · Extra Data Types（额外数据类型）

官方文档: https://fastapi.tiangolo.com/tutorial/extra-data-types/

概念：除了 int/str/float/bool，FastAPI + Pydantic 还支持很多更复杂的数据类型，
它们同样获得：编辑器支持、数据转换、校验、自动文档。

常用额外类型（请求里是字符串，函数里是 Python 原生对象）：
  * UUID        -> 请求里是 str，函数里是 uuid.UUID
  * datetime    -> 请求里是 ISO 8601 字符串，函数里是 datetime.datetime
  * date        -> "2008-09-15"
  * time        -> "14:23:55.003"
  * timedelta   -> 请求里是秒数 float，函数里是 timedelta
  * frozenset   -> 像 set 一样自动去重
  * bytes       -> 请求里是 str，函数里是 bytes（binary 格式）
  * Decimal     -> 像 float 一样处理

运行：
  uv run fastapi dev tutorial/12_extra_data_types.py

试着访问：
  * POST http://127.0.0.1:8000/items/  发送：
    {
      "start_datetime": "2023-01-01T12:00:00Z",
      "end_datetime": "2023-01-02T12:00:00Z",
      "repeat_at": "12:30:00",
      "process_after": 60,
      "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
      "data": "hello bytes",
      "items": [1, 1, 2, 3, 3],
      "price": 19.99
    }
  响应里会看到：end_datetime - start_datetime 算出的 timedelta
"""

from datetime import date, datetime, time, timedelta
from decimal import Decimal
from uuid import UUID

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    # 直接声明复杂类型即可，Pydantic 自动转换和校验
    id: UUID            # 通用唯一标识符
    start_datetime: datetime
    end_datetime: datetime
    repeat_at: time
    process_after: timedelta
    release_date: date
    data: bytes
    tags: frozenset[int]    # 集合，自动去重
    price: Decimal


@app.post("/items/")
async def create_item(item: Item):
    # 函数里拿到的都是原生 Python 对象，可以直接做运算
    # 比如算两个 datetime 的差，得到 timedelta
    elapsed = item.end_datetime - item.start_datetime
    return {
        "item_id": item.id,
        "elapsed_seconds": elapsed.total_seconds(),
        "process_after": item.process_after.total_seconds(),
        "repeat_at": item.repeat_at.isoformat(),
        "tags": list(item.tags),
        "price": float(item.price),
    }
