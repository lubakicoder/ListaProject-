from fastapi import APIRouter
from fastapi.responses import JSONResponse


router=APIRouter(prefix='/auth', tags=['Auths'])

@router.get('/')
async def auth():
    resp={'msg': 'Auth'}
    return JSONResponse(resp)