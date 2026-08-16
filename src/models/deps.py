from .db import SessionLocal


def conectar():
    try:
        db=SessionLocal()
        yield db
    finally:
        db.close()