"""
第 23 章 · Request Forms and Files（表单和文件混合）

官方文档: https://fastapi.tiangolo.com/tutorial/request-forms-and-files/

概念：一个接口里同时接收普通表单字段和文件上传。
  * File 和 Form 可以混用；File 是 Form 的子类
  * 可以同时用 bytes、UploadFile、str 类型的参数
  * 记得先安装 python-multipart：
      uv add python-multipart

运行：
  uv run fastapi dev tutorial/23_request_forms_and_files.py

试着访问：
  curl -X POST http://127.0.0.1:8000/files/ \
    -F "file=@tutorial/README.md" \
    -F "token=secret123" \
    -F "description=一份文档"
"""

from typing import Annotated

from fastapi import FastAPI, File, Form, UploadFile

app = FastAPI()


@app.post("/files/")
async def create_file(
    # 普通表单字段：token 必填（来自 Form）
    token: Annotated[str, Form()],
    # 可选表单字段
    description: Annotated[str | None, Form()] = None,
    # 文件：bytes 形式
    file: Annotated[bytes | None, File()] = None,
    # 文件：UploadFile 形式
    file_upload: Annotated[UploadFile | None, File()] = None,
):
    return {
        "token": token,
        "description": description,
        "file_size": len(file) if file else 0,
        "upload_filename": file_upload.filename if file_upload else None,
    }
