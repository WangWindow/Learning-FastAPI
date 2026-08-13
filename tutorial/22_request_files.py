"""
第 22 章 · Request Files（请求文件）

官方文档: https://fastapi.tiangolo.com/tutorial/request-files/

概念：接收客户端上传的文件，两种方式：
  1. bytes：小文件，直接全部读进内存（返回 bytes）
  2. UploadFile：大文件更合适，边读边处理，还自带
     filename / content_type 元数据；有 async read / write / seek 方法
  3. 多个文件：list[bytes] 或 list[UploadFile]

  * 文件参数用 File() 声明（File 是 Form 的子类，所以走表单格式）
  * 需要 python-multipart：
      uv add python-multipart
  * 注意：多文件上传时需要先安装 python-multipart 并重启

运行：
  uv run fastapi dev tutorial/22_request_files.py

试着访问：
  curl -X POST http://127.0.0.1:8000/files/ \
    -F "file=@tutorial/README.md"
  curl -X POST http://127.0.0.1:8000/files/upload/ \
    -F "file=@tutorial/README.md"
  curl -X POST http://127.0.0.1:8000/files/multiple/ \
    -F "files=@tutorial/README.md" -F "files=@pyproject.toml"
"""

from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, File, UploadFile

app = FastAPI()


@app.post("/files/")
async def create_file(file: Annotated[bytes, File()]):
    # 方式 1：bytes —— 整个文件读进内存
    return {"file_size": len(file)}


@app.post("/files/upload/")
async def create_upload_file(file: UploadFile):
    # 方式 2：UploadFile —— 更常用，带元数据，可异步读取
    # 注意路径遍历风险：绝不能直接信任 filename 去拼路径写文件！
    contents = await file.read()  # 异步读全部内容
    safe_name = Path(file.filename or "").name  # 只取文件名，防止 ../ 穿越
    return {
        "filename": safe_name,
        "content_type": file.content_type,
        "size": len(contents),
        "content_preview": contents[:50].decode(errors="replace"),
    }


@app.post("/files/multiple/")
async def create_multiple_files(files: Annotated[list[UploadFile], File()]):
    # 多个文件：逐个读取并返回各自大小
    return {"sizes": [len(await f.read()) for f in files]}
