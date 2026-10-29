# python -m uvicorn api.main:app --reload --app-dir app
from fastapi import FastAPI, Query, status
from api.routers import interviews

app = FastAPI(
    title="AI Interview coach",
    description="An API for practicing and evaluating job interviews.",
    version="0.2.0",
)

@app.get("/health")
def health_check() -> dict[str, str]:
    """Return the API health status."""
    return {"status":"ok"}


app.include_router(interviews.router)



        
    