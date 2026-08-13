"""
第 46 章 · Frontend（托管前端应用）

官方文档: https://fastapi.tiangolo.com/tutorial/frontend/

概念：很多前端工具（Vite、Astro、React 等）会构建出纯静态文件目录
（通常是 dist/）。用 app.frontend() 可以直接托管这些文件：
  * app.frontend("/", directory="dist")：把 dist 目录挂在根路径
  * 优先级：先匹配你写的 API 路由，匹配不到才走前端文件，
    所以 API 完全不受影响
  * fallback="auto"（默认）：如果前端目录里有 index.html，
    浏览器直接访问前端路由（如 /dashboard/settings）时自动回退到
    index.html，交给前端框架做客户端路由
  * router.frontend()：可以把前端挂在某个 APIRouter 的前缀下
  * check_dir：开发时（fastapi dev）目录不存在只警告，生产环境会报错

运行：
  uv run fastapi dev tutorial/46_frontend.py

试着访问：
  * http://127.0.0.1:8000/           -> 返回 dist/index.html
  * http://127.0.0.1:8000/settings   -> 自动回退到 index.html（客户端路由）
  * http://127.0.0.1:8000/api/items  -> 还是正常走 API 路由（优先级更高）
"""

from pathlib import Path

from fastapi import FastAPI

# 用 __file__ 定位 dist 目录，这样从任何目录运行都能找到
DIST_DIR = Path(__file__).parent / "dist"

app = FastAPI()


# 先声明一个普通 API 路由，验证"路由优先于前端文件"
@app.get("/api/items")
async def read_items():
    return [{"name": "Foo"}]


# 托管前端：根路径下的静态文件 + 客户端路由回退
app.frontend("/", directory=str(DIST_DIR))
