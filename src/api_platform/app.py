from fastapi import FastAPI

app = FastAPI(title="Lab IoT Platform API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
