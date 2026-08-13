"""
第 44 章 · Background Tasks（后台任务）

官方文档: https://fastapi.tiangolo.com/tutorial/background-tasks/

概念：有些操作不需要等客户端（比如发邮件、写日志），可以放到
"后台任务"里：接口先立刻返回响应，任务在响应发送完之后异步执行。
  * 用 BackgroundTasks 参数 + add_task(func, *args) 注册任务
  * 适合轻量任务；重任务应使用更专业的消息队列（如 Celery）
  * 后台任务同样能在"依赖"里注册（借助 yield 依赖，
    在依赖里拿到的 background_tasks 会延迟到响应后执行）

运行：
  uv run fastapi dev tutorial/44_background_tasks.py

试着访问：
  curl -X POST http://127.0.0.1:8000/send-notification/alice@example.com
  -> 接口立即返回 "Notification sent in the background"
  -> 稍等片刻，当前目录生成 log.txt 记录后台写入的内容
  cat log.txt
"""

from typing import Annotated

from fastapi import BackgroundTasks, Depends, FastAPI

app = FastAPI()


def write_notification(email: str, message: str = ""):
    # 后台任务函数：响应发送后才执行
    with open("log.txt", "w") as f:
        f.write(f"notification for {email}: {message}\n")
    print(f"[background] wrote notification for {email}")


@app.post("/send-notification/{email}")
async def send_notification(email: str, background_tasks: BackgroundTasks):
    # 注册后台任务，立即返回响应
    background_tasks.add_task(write_notification, email, message="some notification")
    return {"message": "Notification sent in the background"}


# ---------- 进阶：在依赖里也能注册后台任务 ----------
def get_db(background_tasks: BackgroundTasks):
    # yield 依赖里注册任务：会在响应发送后执行
    background_tasks.add_task(write_notification, "dep@example.com", "from dependency")
    yield {"db": "connection"}


DbDep = Annotated[dict, Depends(get_db)]


@app.post("/with-dep/{email}")
async def with_dep(email: str, db: DbDep):
    return {"message": "dependency also queued a background task"}
