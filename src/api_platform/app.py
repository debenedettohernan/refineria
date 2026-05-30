from fastapi import FastAPI
from src.api_platform.routes import kpi_stub

app = FastAPI(title="Lab IoT Platform API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/kpis")
def kpis() -> dict[str, float | int]:
    return kpi_stub()
