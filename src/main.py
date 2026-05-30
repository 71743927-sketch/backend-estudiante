from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from src.apis.estudiante_api import router as estudiante_router
from src.apis.persona_api import routerPersona

app = FastAPI(
    title="API Estudiante y Persona",
    description="Backend FastAPI con endpoints para estudiante y persona",
    version="1.0.0"
)

app.include_router(
    estudiante_router,
    prefix="/api/estudiante",
    tags=["estudiante"]
)

app.include_router(
    routerPersona,
    prefix="/api/persona",
    tags=["persona"]
)


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")
