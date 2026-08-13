"""
第 31 章 · Dependencies in path operation decorators（路径操作装饰器中的依赖）

官方文档: https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-in-path-operation-decorators/

概念：有些依赖需要在接口执行前校验（比如检查 Header 里的密钥），
但返回结果接口根本用不到。这时不必把它们写成参数，可以直接放在
装饰器里：

    @app.get("/items/", dependencies=[Depends(verify_token)])

  * 依赖仍会照常执行（不通过就返回错误）
  * 但返回值不会传给接口函数（接口签名保持干净）
  * 适用于：权限校验、简单的全局前置检查等

运行：
  uv run fastapi dev tutorial/31_dependencies_in_decorator.py

试着访问：
  curl http://127.0.0.1:8000/items/                    -> 422 缺少 X-Token
  curl http://127.0.0.1:8000/items/ -H "X-Token: fake-super-secret-token" -> 200
"""

from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException

app = FastAPI()


# 校验函数：检查 X-Token 头，不通过就抛 400
def verify_token(x_token: Annotated[str, Header()]):
    if x_token != "fake-super-secret-token":
        raise HTTPException(status_code=400, detail="X-Token header invalid")
    return {"token": x_token}


# 依赖放在装饰器里：它执行校验，但返回值不注入接口参数
@app.get("/items/", dependencies=[Depends(verify_token)])
async def read_items():
    return [{"item": "Foo"}, {"item": "Bar"}]
