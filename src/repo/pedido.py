from src.models.db import Pedido
from src.schemas import pedido
from sqlalchemy.orm import Session


class RepoPedido:

    @staticmethod
    def criar(db: Session, p: pedido.CriarPedido):
        novo=Pedido(p.status, p.usuario, p.preco)
        db.add(novo)
        db.commit()
        db.refresh(novo)

    @staticmethod
    def listar(db: Session):
        return db.query(Pedido).all()

    @staticmethod
    def apagar(db: Session, id: int):
        pedido=db.query(Pedido).filter(Pedido.id==id).first()
        db.delete(pedido)
        db.commit()

    @staticmethod
    def actualizar(db: Session, id: int, p: pedido.SchemasPedido):
        novo=db.query(Pedido).filter(Pedido.id==id).first()
        novo.status=p.status
        novo.preco=p.preco
        db.commit()
        db.refresh(novo)