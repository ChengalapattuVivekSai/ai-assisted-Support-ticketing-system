from fastapi import FastAPI
from app.api import tickets

app = FastAPI(title="AsyncAssist Backend")

app.include_router(tickets.router)
