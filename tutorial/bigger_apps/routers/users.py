"""users 路由模块"""

from fastapi import APIRouter, Depends

from ..dependencies import get_token_header

router = APIRouter(
    prefix="/users",
    tags=["users"],
    # 路由级依赖：本模块所有接口都先校验 X-Token 头
    dependencies=[Depends(get_token_header)],
)


@router.get("/")
async def read_users():
    return [{"username": "Rick"}, {"username": "Morty"}]


@router.get("/me")
async def read_user_me():
    return {"username": "fakecurrentuser"}


@router.get("/{username}")
async def read_user(username: str):
    return {"username": username}
