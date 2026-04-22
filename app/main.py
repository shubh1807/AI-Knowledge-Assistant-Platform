from fastapi import FastAPI

from app.core.database import Base, engine
from app.models import document, user  # noqa: F401 — register models before create_all
from app.api.auth import router as auth_router
from app.api.documents import router as docs_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Knowledge Assistant Platform")

app.include_router(auth_router)
app.include_router(docs_router)


@app.get("/")
async def read_root():
    return {"Hello": "World"}
