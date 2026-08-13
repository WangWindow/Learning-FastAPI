"""
第 33 章 · Dependencies with yield（带 yield 的依赖）

官方文档: https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/

概念：依赖函数里用 yield 分割成两段：
  * yield 之前：进入依赖时执行（如建立数据库连接）
  * yield 之后：接口执行完再执行（如关闭连接、提交/回滚、清理资源）
  * 顺序：yield 后的代码在响应发送完之后运行

高级用法：
  * 可以用 try / except / finally 捕获接口执行期间的异常
    （yield 之后抛出的异常说明客户端可能收到了错误响应）
  * Depends(..., scope="function")：让"带 yield 的依赖"能提前退出，
    适用于认证失败时不再执行后续（但 scope 是 0.106 之后的新特性，
    一般场景用不到，了解即可）

运行：
  uv run fastapi dev tutorial/33_dependencies_with_yield.py

试着访问：
  curl http://127.0.0.1:8000/items/ -> 控制台看到
    "进入依赖（模拟打开 DB 连接）..." -> 响应 -> "退出依赖（关闭 DB 连接）"
  curl http://127.0.0.1:8000/items/error -> 依赖里 finally 仍会执行清理
"""

from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI()


# 带 yield 的依赖：模拟打开/关闭数据库连接
def get_db():
    print("进入依赖：模拟打开 DB 连接...")
    try:
        yield {"connection": "db-conn-1"}  # yield 出依赖值
    except Exception:
        # 接口执行期间抛异常会在这里捕获
        print("接口执行出错了，回滚事务")
        raise
    finally:
        print("退出依赖：关闭 DB 连接（无论成败都会执行）")


DbDep = Annotated[dict, Depends(get_db)]


@app.get("/items/")
async def read_items(db: DbDep):
    print("接口函数：用", db, "查询商品")
    return [{"item": "Foo"}]


@app.get("/items/error")
async def read_items_error(db: DbDep):
    # 故意抛错，验证 finally 清理仍然执行
    raise RuntimeError("boom!")
