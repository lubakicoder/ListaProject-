from fastapi import FastAPI


app=FastAPI(title='Estudo FastAPI', version='0.1')
from src.routes import auth
from src.routes import order
app.include_router(auth.router)
app.include_router(order.router)