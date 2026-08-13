"""
第 49 章 · Debugging（调试）

官方文档: https://fastapi.tiangolo.com/tutorial/debugging/

概念：想让代码在 IDE 里"逐行调试"（打断点、看变量），需要：
  * 在代码里直接调用 uvicorn.run(app, ...) 启动服务器
    （而不是用 fastapi dev 命令）
  * 这样 Python 解释器就是你 IDE 里运行的那一个，
    调试器能捕捉到请求处理的过程
  * reload=True 开启热重载；想调试时建议先关掉 reload

运行方式（注意：不是 fastapi dev，而是直接运行 Python）：
  uv run python tutorial/49_debugging.py

然后在 IDE（VS Code / PyCharm）里给接口函数打断点，
浏览器请求 http://127.0.0.1:8000/items/1，就能停在断点上调试了。
"""

from fastapi import FastAPI

app = FastAPI()


@app.get("/items/{item_id}")
async def read_item(item_id: int):
    # 在这里打断点，观察 item_id 的值
    return {"item_id": item_id}


if __name__ == "__main__":
    import uvicorn

    # 直接在代码里启动服务器，便于 IDE 调试
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
