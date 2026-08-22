from sqlalchemy import create_engine, Column, String, Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker
from src.core.config import Config


db=create_engine(Config.DB)
SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=db)
Base=declarative_base()

class Usuario(Base):
    __tablename__='usuarios'
    id=Column('id', Integer, primary_key=True, autoincrement=True)
    nome=Column('nome', String)
    email=Column('email', String, nullable=False)
    senha=Column('senha', String)
    ativo=Column('ativo', Boolean)
    admin=Column('admin', Boolean, default=False)

    def __init__(self, nome, email, senha, ativo=True, admin=False):
        self.nome=nome
        self.email=email
        self.senha=senha
        self.ativo=ativo
        self.admin=admin

class Pedido(Base):
    __tablename__='pedidos'

    id=Column('id', Integer, primary_key=True, autoincrement=True)
    status=Column('status', String, default='PENDENTE')
    usuario=Column('usuario', ForeignKey('usuarios.id'))
    preco=Column('preco', Float)
    #items=

    def __init__(self, usuario, status, preco=0):
        self.usuario=usuario
        self.status=status
        self.preco=preco


class ItemPedido(Base):
    __tablename__='itenspedido'

    id=Column('id', Integer, primary_key=True, autoincrement=True)
    quantidade=Column('quantidade', Integer)
    sabor=Column('sabor', String)
    tamanho=Column('tamanho', String)
    preco=Column('preco', Float)
    pedido=Column('pedido', ForeignKey('pedidos.id'))

    def __init__(self, quantidade, sabor, tamanho, preco, pedido):
        self.quantidade=quantidade
        self.sabor=sabor
        self.tamanho=tamanho
        self.preco=preco
        self.pedido=pedido

