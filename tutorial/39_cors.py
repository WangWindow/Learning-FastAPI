"""
第 39 章 · CORS（跨域资源共享）

官方文档: https://fastapi.tiangolo.com/tutorial/cors/

概念：浏览器出于安全（同源策略），默认禁止页面里的 JS 去请求
"不同源"（不同协议/域名/端口）的服务器。CORS 就是让服务器
明确告诉浏览器"我允许哪些来源跨域访问我"。

用 CORSMiddleware 配置：
  * allow_origins: 允许的来源列表（"*" = 全部）
  * allow_credentials: 是否允许带 Cookie 凭证（true 时不能配 "*"）
  * allow_methods: 允许的 HTTP 方法
  * allow_headers: 允许的请求头

运行：
  uv run fastapi dev tutorial/39_cors.py

试着访问：
  curl -i http://127.0.0.1:8000/items/ -H "Origin: https://example.com"
  -> 响应头里有 Access-Control-Allow-Origin
  如果带 Options 预检请求，也会看到 Access-Control-Allow-* 头
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 配置 CORS：允许来自这几个来源的跨域请求
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8080",
        "http://127.0.0.1:8080",
    ],
    allow_credentials=True,  # 允许携带 Cookie
    allow_methods=["*"],     # 允许所有方法
    allow_headers=["*"],     # 允许所有请求头
)


@app.get("/items/")
async def read_items():
    return [{"item": "Foo"}]
