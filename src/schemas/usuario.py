from pydantic import BaseModel


class SchemasUsuario(BaseModel):
    nome: str
    email: str

class CriarUsuario(SchemasUsuario):
    nome: str
    email: str
    senha: str

class Usuario(SchemasUsuario):
    id: int

    class Config:
        from_attributes=True
