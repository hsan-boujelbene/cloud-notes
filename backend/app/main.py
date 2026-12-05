from fastapi import FastAPI

app = FastAPI(title="Cloud Notes API")


@app.get("/health")
def health() -> dict[str, str]:
    """Simple liveness check: if this answers, the server is up."""
    return {"status": "ok"}
