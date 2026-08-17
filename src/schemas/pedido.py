from pydantic import BaseModel, Field


class SchemasPedido(BaseModel):
    status: str
    preco: float

class CriarPedido(SchemasPedido):
    status: str=Field(...)
    usuario: int=Field(..., gt=0)
    preco: float=Field(..., gt=0)

class Pedido(SchemasPedido):
    id: int

    class Config:
        from_attributes=True
