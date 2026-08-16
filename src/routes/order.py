from fastapi import APIRouter
from fastapi.responses import JSONResponse


router=APIRouter(prefix='/pedidos', tags=['pedidos'])

@router.get('/')
async def pedidos():
    resp={'msg': 'Order'}
    return JSONResponse(resp)