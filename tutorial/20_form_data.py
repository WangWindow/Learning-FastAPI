"""
第 20 章 · Form Data（表单数据）

官方文档: https://fastapi.tiangolo.com/tutorial/request-forms/

概念：接收 HTML 表单（application/x-www-form-urlencoded）而不是 JSON。
  * 用 Form() 声明参数，注意必须显式用 Form()，否则会被当作 query
  * 需要先安装 python-multipart：
      uv add python-multipart
  * 注意：表单是"单键值"格式，不能表示嵌套结构，也没有 JSON 那么复杂；
    如果数据是 JSON 结构，就还是用 Body。

运行：
  uv run fastapi dev tutorial/20_form_data.py

试着访问：
  * http://127.0.0.1:8000/docs 里找到 POST /login/（表单类型）
  * 或用 curl：
      curl -X POST http://127.0.0.1:8000/login/ \
        -d "username=alice&password=secret"
"""

from typing import Annotated

from fastapi import FastAPI, Form

app = FastAPI()


@app.post("/login/")
async def login(
    # Form 参数：username 必填，password 必填
    username: Annotated[str, Form()],
    password: Annotated[str, Form()],
):
    return {"username": username}
