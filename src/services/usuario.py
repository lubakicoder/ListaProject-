from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.repo.usuario import RepoUsuario
from src.schemas import usuario
from src.models.db import Usuario


def ServiceUsuarioCadastro(db: Session, u: usuario.CriarUsuario):
    if RepoUsuario.usuario_email(db, u.email):
        raise HTTPException(status_code=400, detail='E-mail já existente')
    else:
        RepoUsuario.criar(db, u)

def ServiceUsuarioLogin(db: Session, u: usuario.CriarUsuario):
    if not RepoUsuario.usuario_email(db, u.email):
        raise HTTPException(status_code=404, detail='Usuario não encontrado')
    else:
        if u.email == Usuario.email and u.senha == Usuario.senha:
            return True
    return False

def ServiceUsuarioLista(db: Session):
    if len(RepoUsuario.listar(db))==0:
        return []
    else:
        return RepoUsuario.listar(db)

def ServiceUsuarioAct(db: Session, id: int, u: usuario.SchemasUsuario):
    try:
        RepoUsuario.actualizar(db, id, u)
    except:
        raise HTTPException(status_code=400, detail='Erro na actualização')

def ServiceUsuarioDel(db: Session, id: int):
    try:
        RepoUsuario.apagar(db, id)
    except:
        raise HTTPException(status_code=400, detail='Erro ao deletar')