import uvicorn
from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware

from core.database import get_db
from settings import HOST, PORT
from users.routers import router as users_router
from auth.routers import router as auth_router
from notes.routers import router as notes_router
from core.database import AsyncSessionLocal
from auth.services import cleanup_sessions
from core.logging import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage application lifespan events including startup cleanup and shutdown logging.
    Args:
        app (FastAPI): The FastAPI application instance.
    """
    
    logger.info("Application startup")

    # Startup logic
    async with AsyncSessionLocal() as db:
        await cleanup_sessions(db)

    yield

    # Shutdown logic
    logger.info("Application shutdown")

def create_app() -> FastAPI:
    """
    Creates and configures a FastAPI application.
    This function initializes a FastAPI application instance, configures Cross-Origin Resource Sharing (CORS),
    and registers the application's routers.
    Returns:
        FastAPI: An instance of the FastAPI application.
    """

    app = FastAPI(lifespan= lifespan)

    register_routers(app)
    handle_cors(app)
    return app

def register_routers(app: FastAPI):
    """
    Register API routers to the FastAPI application.
    Args:
        app (FastAPI): The FastAPI application instance.
    """

    app.include_router(users_router)
    app.include_router(auth_router)
    app.include_router(notes_router)

def handle_cors(app: FastAPI):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:8000",   # frontend dev
            # "https://yourdomain.com",  # production frontend
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


app: FastAPI= create_app()


# Application's Health check apis below:
# ------------------------------------------------------------------

@app.get("/health/app")
async def app_health_check() -> str:
    return "Yokoso(ようこそ)!"

@app.get("/health/db")
async def db_health_check(db: AsyncSession = Depends(get_db)):
    result = await db.execute(text("SELECT 1"))
    return {"db": result.scalar()}


if __name__ == "__main__":
    uvicorn.run(
        app="main:app", 
        host=HOST, 
        port=PORT, 
        reload=True
    )
