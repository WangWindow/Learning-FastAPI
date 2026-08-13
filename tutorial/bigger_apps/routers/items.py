"""items 路由模块"""

from fastapi import APIRouter, Depends

from ..dependencies import get_token_header

# 把公共配置（prefix/tags/responses/dependencies）统一放在 router 上，
# 避免在每个接口上重复写
router = APIRouter(
    prefix="/items",
    tags=["items"],
    dependencies=[Depends(get_token_header)],
)


@router.get("/")
async def read_items():
    return [{"name": "Foo"}, {"name": "Bar"}]


@router.get("/{item_id}")
async def read_item(item_id: str):
    return {"item_id": item_id}
