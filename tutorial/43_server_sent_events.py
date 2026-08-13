"""
第 43 章 · Server-Sent Events (SSE)（服务器推送事件）

官方文档: https://fastapi.tiangolo.com/tutorial/server-sent-events/

概念：SSE 让服务器"主动"持续给浏览器推送消息（单向流）。
  * 用 response_class=EventSourceResponse + yield 输出事件
  * 每个事件格式：event 类型 + data 数据（可带 id）
  * yield 普通对象（如 Pydantic 模型）会被自动 JSON 序列化成 data
  * 用 ServerSentEvent(...) 可以精细控制 event / id / retry 字段
  * 用 raw_data 可以直接输出原始字符串
  * 浏览器端用 EventSource API 接收；服务端自动发 keep-alive

运行：
  uv run fastapi dev tutorial/43_server_sent_events.py

试着访问：
  curl -N http://127.0.0.1:8000/events      -> 看到一条条推送
  curl -N http://127.0.0.1:8000/events/raw  -> 自定义 event 名
  浏览器里也可以用：
  new EventSource("http://127.0.0.1:8000/events").onmessage = e => console.log(e.data)
"""

from collections.abc import AsyncIterable

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse, ServerSentEvent
from pydantic import BaseModel

app = FastAPI()


class Message(BaseModel):
    message: str


# 方式 1：yield 普通对象，自动 JSON 序列化
@app.get("/events", response_class=EventSourceResponse)
async def events() -> AsyncIterable[Message]:
    import asyncio

    for i in range(10):
        await asyncio.sleep(0.5)
        yield Message(message=f"hello {i}")


# 方式 2：yield ServerSentEvent 精细控制字段
@app.get("/events/raw", response_class=EventSourceResponse)
async def events_raw() -> AsyncIterable[ServerSentEvent]:
    import asyncio

    for i in range(5):
        await asyncio.sleep(0.5)
        yield ServerSentEvent(
            data={"count": i},
            event="count",      # 自定义事件名
            id=str(i),          # 事件 ID
        )
