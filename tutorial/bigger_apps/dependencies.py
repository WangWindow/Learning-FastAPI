"""共享依赖：校验自定义 X-Token 请求头（教学演示用，真实项目请用 Security 工具）"""

from fastapi import Header, HTTPException


async def get_token_header(x_token: str = Header()):
    if x_token != "fake-super-secret-token":
        raise HTTPException(status_code=400, detail="X-Token header invalid")
    return x_token
