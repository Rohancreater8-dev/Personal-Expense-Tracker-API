from fastapi import FastAPI
from database import engine, Base
from models import Expense
from router.expense import router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(router)
