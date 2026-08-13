"""
第 14 章 · Header Parameters（Header 参数）

官方文档: https://fastapi.tiangolo.com/tutorial/header-params/

概念：Header 参数和 Query/Cookie 类似，但要显式用 Header() 声明。
特点：
  * 参数名里的下划线 _ 会自动转成连字符 -（HTTP 头更常用连字符）
    比如声明 x_token，实际匹配的请求头是 X-Token
  * 用 convert_underscores=False 可以关闭这个转换
  * 同一个 header 可以重复发送多次，用 list[str] 接收

运行：
  uv run fastapi dev tutorial/14_header_params.py

试着访问：
  curl http://127.0.0.1:8000/items/ -H "X-Token: foo" -H "X-Token: bar"
  curl http://127.0.0.1:8000/items/            -> 默认值 None
  curl http://127.0.0.1:8000/items/ -H "X-Token: foo, bar"  -> list 拆开成2项
"""

from typing import Annotated

from fastapi import FastAPI, Header

app = FastAPI()


@app.get("/items/")
async def read_items(
    # 声明了 x_token，实际匹配请求头 X-Token（下划线自动转连字符）
    x_token: Annotated[list[str] | None, Header()] = None,
    # 用户代理头：用下划线声明 user_agent，也自动转成 User-Agent
    user_agent: Annotated[str | None, Header()] = None,
):
    return {"X-Token": x_token, "User-Agent": user_agent}


@app.get("/items/raw")
async def read_items_raw(
    # convert_underscores=False：不再转换，_ 原样保留
    strange_header: Annotated[str | None, Header(convert_underscores=False)] = None,
):
    return {"strange_header": strange_header}
