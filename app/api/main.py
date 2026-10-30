# python -m uvicorn api.main:app --reload --app-dir app
import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from api.routers import interviews
from config.logging_config import configure_logging
from fastapi.middleware.cors import CORSMiddleware
from config.logging_config import settings

logger = logging.getLogger(__name__)

configure_logging()

app = FastAPI(
    title="AI Interview coach",
    description="An API for practicing and evaluating job interviews.",
    version="0.2.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

@app.exception_handler(Exception)
async def unexpected_error_handler(
    request: Request,
    error: Exception,
) -> JSONResponse:
    # Record the ful error for developers, without exposing it to clients.
    logger.exception(
        "Unexpected error while processing %s %s",
        request.method,
        request.url.path,
        exc_info=error,
    )

@app.get("/health")
def health_check() -> dict[str, str]:
    """Return the API health status."""
    return {"status":"ok"}


app.include_router(interviews.router)



        
    