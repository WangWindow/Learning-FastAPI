"""
第 47 章 · Static Files（静态文件）

官方文档: https://fastapi.tiangolo.com/tutorial/static-files/

概念：用 StaticFiles 托管静态资源（图片、CSS、JS 等）。
  * app.mount("/static", StaticFiles(directory="static"), name="static")
  * mount 会把整个目录挂在指定路径前缀下
  * 注意：StaticFiles 挂在 URL 后所有请求都交给它处理，
    如果挂 "/" 会覆盖掉所有 API 路由（所以要挂子路径）
  * 和上一章 app.frontend() 的区别：frontend 是"低优先级"路由，
    API 优先；而 mount 挂载的 StaticFiles 会接管整个子路径

运行：
  uv run fastapi dev tutorial/47_static_files.py

试着访问：
  * http://127.0.0.1:8000/static/hello.txt  -> 显示文本文件
  * http://127.0.0.1:8000/static/不存在.txt  -> 404
"""

from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

# 用 __file__ 定位 static 目录
STATIC_DIR = Path(__file__).parent / "static"

app = FastAPI()

# 把 static 目录挂到 /static 路径下
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


# 普通 API 不受影响
@app.get("/items/")
async def read_items():
    return [{"item": "Foo"}]
