from sqlalchemy.orm import Session
from src.models.db import Usuario
from src.schemas import usuario


class RepoUsuario:

    @staticmethod
    def criar(db: Session, usuario: usuario.CriarUsuario):
        user=Usuario(usuario.nome, usuario.email, usuario.senha)
        db.add(user)
        db.refresh(user)
        db.commit()

    @staticmethod
    def listar(db: Session):
        return db.query(Usuario).all()

    @staticmethod
    def apagar(db: Session, user: usuario.Usuario):
        id=db.query(Usuario).filter(Usuario.id==user).first()
        db.delete(id)
        db.commit()

    @staticmethod
    def actualizar(db: Session, id: int, user: usuario.SchemasUsuario):
        u=db.query(Usuario).filter(Usuario.id==id).first()
        u.nome=user.nome
        u.email=user.email
        db.refresh(u)
        db.commit()