"""
第 12 章 · Handling Errors（错误处理）

官方文档: https://fastapi.tiangolo.com/tutorial/handling-errors/

概念：
  * HTTPException：用 raise（不是 return！）抛出带状态码的 HTTP 错误
      - raise 会立即终止当前请求，后面的代码不会执行
      - detail 可以是任意 JSON 可序列化的值（str/dict/list）
      - 还可以加自定义 headers（比如某些安全场景）
  * @app.exception_handler()：注册自定义异常处理器，捕获自定义异常
  * 可以覆盖 FastAPI 默认的校验错误处理器（RequestValidationError）

运行：
  uv run fastapi dev tutorial/12_handling_errors.py

试着访问：
  * GET http://127.0.0.1:8000/items/foo   -> 200 正常
  * GET http://127.0.0.1:8000/items/bar   -> 404 {"detail": "Item not found"}
  * GET http://127.0.0.1:8000/items/-1    -> 422（故意的，看 detail 是 dict）
  * GET http://127.0.0.1:8000/unicorns/yolo -> 418 {"message": "Oops! ..."}
  * GET http://127.0.0.1:8000/numbers/abc   -> 纯文本校验错误（自定义处理器覆盖了默认 JSON）
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, PlainTextResponse

app = FastAPI()

items = {"foo": "The Foo Wrestlers"}


# ---------- 0. 一个 int 参数接口，用来触发"请求校验错误" ----------
# 访问 /numbers/abc 会触发 RequestValidationError，被下面的处理器捕获
@app.get("/numbers/{num}")
async def read_number(num: int):
    return {"num": num}


# ---------- 1. 基本 HTTPException ----------
@app.get("/items/{item_id}")
async def read_item(item_id: str):
    if item_id == "-1":
        # detail 可以是 dict！
        raise HTTPException(
            status_code=422,
            detail={"message": "负数的 item_id 无效", "hint": "试试 foo"},
            headers={"X-Error": "negative-id"},
        )
    if item_id not in items:
        # raise 而不是 return：立即终止请求，返回 404
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item": items[item_id]}


# ---------- 2. 自定义异常 + 异常处理器 ----------
class UnicornException(Exception):
    def __init__(self, name: str):
        self.name = name


# 全局注册：任何地方 raise UnicornException 都会被这里捕获
@app.exception_handler(UnicornException)
async def unicorn_exception_handler(request: Request, exc: UnicornException):
    return JSONResponse(
        status_code=418,
        content={"message": f"Oops! {exc.name} did something. There goes a rainbow..."},
    )


@app.get("/unicorns/{name}")
async def read_unicorn(name: str):
    if name == "yolo":
        raise UnicornException(name=name)
    return {"unicorn_name": name}


# ---------- 3. 覆盖默认的请求校验错误处理器 ----------
# 默认校验错误是 JSON 数组格式；这里改成纯文本格式
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = [
        f"{'.'.join(str(x) for x in err['loc'])}: {err['msg']}" for err in exc.errors()
    ]
    return PlainTextResponse(
        "Validation errors:\n" + "\n".join(errors), status_code=422
    )
