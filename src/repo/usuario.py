from sqlalchemy.orm import Session
from src.models.db import Usuario
from src.schemas import usuario


class RepoUsuario:

    @staticmethod
    def criar(db: Session, usuario: usuario.CriarUsuario):
        user=Usuario(usuario.nome, usuario.email, usuario.senha)
        if not db.query(Usuario).filter(Usuario.id==1).first():
            u=Usuario('doa', 'doa@gmail.com', '1234')
            db.add(u)
            db.commit()
            db.refresh(u)
        else:
            db.add(user)
            db.commit()
            db.refresh(user)

    @staticmethod
    def listar(db: Session):
        return db.query(Usuario).all()

    @staticmethod
    def apagar(db: Session, id: int):
        user=db.query(Usuario).filter(Usuario.id==id).first()
        db.delete(user)
        db.commit()

    @staticmethod
    def actualizar(db: Session, id: int, user: usuario.SchemasUsuario):
        u=db.query(Usuario).filter(Usuario.id==id).first()
        u.nome=user.nome
        u.email=user.email
        db.commit()
        db.refresh(u)

    @staticmethod
    def usuario_id(db: Session, id: int):
        return db.query(Usuario).filter(Usuario.id==id).first()

    @staticmethod
    def usuario_email(db: Session, email: str):
        return db.query(Usuario).filter(Usuario.email==email).first()