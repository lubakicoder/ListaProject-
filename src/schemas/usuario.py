from pydantic import BaseModel, Field


class SchemasUsuario(BaseModel):
    nome: str
    email: str

class CriarUsuario(SchemasUsuario):
    nome: str=Field(..., min_length=6)
    email: str
    senha: str=Field(..., min_length=6)

class Usuario(SchemasUsuario):
    id: int

    class Config:
        from_attributes=True
