from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from src.services.usuario import (ServiceUsuarioCadastro, ServiceUsuarioLogin, ServiceUsuarioLista, ServiceUsuarioAct, ServiceUsuarioDel)
from src.models.deps import conectar
from src.schemas import usuario
from typing import List


router=APIRouter(prefix='/auth', tags=['Auths'])

@router.get('/')
async def auth():
    resp={'msg': 'Auth'}
    return JSONResponse(resp)

@router.post('/criar', response_model=usuario.SchemasUsuario)
async def cadastro(user: usuario.CriarUsuario ,db: Session=Depends(conectar)):
    ServiceUsuarioCadastro(db, user)
    return JSONResponse(content='Criado com sucesso', status_code=201)

@router.get('/list', response_model=List[usuario.SchemasUsuario])
async def lista(db: Session=Depends(conectar)):
    return ServiceUsuarioLista(db)

@router.put('/act/{id}')
async def act(id: int, user: usuario.SchemasUsuario, db: Session=Depends(conectar)):
    ServiceUsuarioAct(db, id, user)

@router.delete('/del/{id}')
async def deleta(id: int, db: Session=Depends(conectar)):
    ServiceUsuarioDel(db, id)

