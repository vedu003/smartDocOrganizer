from fastapi import FastAPI
from app.routes.upload import router as upload_router

app = FastAPI(title="Smart Document Organizer")

app.include_router(upload_router)