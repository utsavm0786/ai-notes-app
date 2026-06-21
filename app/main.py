from fastapi import FastAPI
from app.db.database import engine, Base
from app.api.v1.routes import auth, notes

# create database tables (for dev; use migrations in prod)
Base.metadata.create_all(bind=engine)

app = FastAPI()

# include routers
app.include_router(auth.router, prefix="", tags=["auth"])
app.include_router(notes.router, prefix="", tags=["notes"])
