from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy import inspect

from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import settings
from app.modules.resources.service import Problem
from app.database.repositories.catalog import interrupt_jobs
from app.database.session import SessionLocal, check_database, engine


@asynccontextmanager
async def lifespan(_app):
    if inspect(engine).has_table("index_jobs"):
        with SessionLocal() as db:
            interrupt_jobs(db)
    yield


app = FastAPI(
    lifespan=lifespan,
    title="Yeyunby DesignForge API",
    version="0.1.0",
    description="Unified UI design research and resource platform API",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")


@app.exception_handler(Problem)
async def resource_problem(request: Request, exc: Problem):
    return JSONResponse(status_code=exc.status, content={"detail": str(exc)})


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "database": "ok" if check_database() else "unavailable",
    }
