"""
第 1 章 · First Steps（起步）

官方文档: https://fastapi.tiangolo.com/tutorial/first-steps/

这一章是整个 FastAPI 的"最小骨架"，包含 5 个步骤：
  1. import FastAPI          —— 导入类
  2. app = FastAPI()         —— 创建应用实例
  3. @app.get("/")           —— 路径操作装饰器（path operation decorator）
  4. async def root()        —— 路径操作函数
  5. return {...}            —— 返回内容（自动转成 JSON）

运行：
  uv run fastapi dev tutorial/01_first_steps.py

试着访问：
  * http://127.0.0.1:8000/            -> {"message": "Hello World"}
  * http://127.0.0.1:8000/docs        -> Swagger UI 交互文档
  * http://127.0.0.1:8000/redoc       -> ReDoc 文档
  * http://127.0.0.1:8000/openapi.json -> 自动生成的 OpenAPI 定义

观察：你什么都没写文档，FastAPI 就根据代码自动生成了接口文档。
"""

from fastapi import FastAPI

# 1 + 2: 导入并创建应用实例
# FastAPI 继承自 Starlette，所以 Starlette 的功能全都能用。
app = FastAPI()


# 3 + 4 + 5: 路径操作
# @app.get("/") 告诉 FastAPI：下面这个函数负责处理
#   - 路径 path 是 "/"
#   - 操作 operation 是 GET 方法
# 除了 get 还有 post / put / delete / patch / options / head / trace
@app.get("/")
async def root():
    # 返回一个 dict，FastAPI 会自动把它序列化成 JSON
    return {"message": "Hello World"}


# 试试把 async def 改成普通 def，效果完全一样
# 也可以加一个 POST 接口，看看 /docs 里会多出什么
@app.post("/echo")
async def echo():
    return {"method": "POST", "path": "/echo"}
