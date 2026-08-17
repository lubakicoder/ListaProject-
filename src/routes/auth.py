from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from src.repo.usuario import RepoUsuario
from sqlalchemy.orm import Session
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
    RepoUsuario.criar(db, user)
    return {'msg':'User criado com sucesso'}

@router.get('/list', response_model=List[usuario.SchemasUsuario])
async def lista(db: Session=Depends(conectar)):
    return JSONResponse(RepoUsuario.listar(db))

@router.put('/act/{id}')
async def act(id: int, user: usuario.SchemasUsuario, db: Session=Depends(conectar)):
    RepoUsuario.actualizar(db=db, id=id, user=user)
    return {'msg':'User actualizado com sucesso'}

@router.delete('/del/{id}')
async def deleta(id: int, db: Session=Depends(conectar)):
    RepoUsuario.apagar(db=db, user=id)
    return {'msg':'User deletado com sucesso'}

