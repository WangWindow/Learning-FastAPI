"""
第 42 章 · Stream JSON Lines（流式 JSON Lines）

官方文档: https://fastapi.tiangolo.com/tutorial/stream-json-lines/

概念：普通接口一次性返回一个 JSON。JSON Lines 是"逐行流式返回"：
客户端每收到一行就是一个独立的 JSON 对象，适合大数据量/长列表，
可以边生成边发送，客户端边接收边处理。
  * 函数用 yield 逐条产出数据
  * 返回类型声明为 Iterable[Item] 或 AsyncIterable[Item]
  * FastAPI 会自动以 JSON Lines 格式（每行一个 JSON）发送

运行：
  uv run fastapi dev tutorial/42_stream_json_lines.py

试着访问：
  curl http://127.0.0.1:8000/items   -> 每行一个 JSON 对象
  curl http://127.0.0.1:8000/items/async
"""

from collections.abc import AsyncIterable, Iterable

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    id: int
    name: str


# 同步生成器：Iterable[Item] 也会被转成 JSON Lines 流
@app.get("/items")
def read_items() -> Iterable[Item]:
    for i in range(5):
        yield Item(id=i, name=f"item-{i}")


# 异步生成器：AsyncIterable[Item]
@app.get("/items/async")
async def read_items_async() -> AsyncIterable[Item]:
    import asyncio

    for i in range(5):
        await asyncio.sleep(0.2)  # 模拟异步取数据
        yield Item(id=i, name=f"async-item-{i}")
