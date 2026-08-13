"""
第 38 章 · Middleware（中间件）

官方文档: https://fastapi.tiangolo.com/tutorial/middleware/

概念：中间件在"每个请求进来之后、路由处理之前"和
"路由处理之后、响应发出去之前"都插入一段代码：
  * 请求头 / 请求体可以在这里检查或修改
  * 响应头 / 响应体可以在这里添加或修改
  * 用 @app.middleware("http") 装饰器声明
  * 函数里调用 call_next(request) 把请求交给下一层（路由）

经典用法：统计每个请求的处理耗时，并加进响应头 X-Process-Time。

运行：
  uv run fastapi dev tutorial/38_middleware.py

试着访问：
  curl -i http://127.0.0.1:8000/items/  -> 响应头里看到 X-Process-Time
  控制台也会打印每次请求的耗时
"""

import time

from fastapi import FastAPI, Request

app = FastAPI()


@app.middleware("http")
async def add_process_time_header(request: Request):
    start_time = time.perf_counter()  # 请求进来时记录开始时间
    # call_next 把请求交给路由层，得到响应
    # ty: ignore[unresolved-reference]
    response = await call_next(request)  # noqa: F821
    process_time = time.perf_counter() - start_time  # 计算耗时
    # 把耗时写进自定义响应头（客户端能看到）
    response.headers["X-Process-Time"] = str(process_time)
    return response


@app.get("/items/")
async def read_items():
    return [{"item": "Foo"}]


@app.get("/slow/")
async def read_slow():
    import asyncio

    await asyncio.sleep(0.5)  # 模拟慢接口，方便观察耗时
    return {"slow": True}
