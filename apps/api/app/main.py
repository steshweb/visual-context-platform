from fastapi import FastAPI


app = FastAPI(
    title="Visual Context Platform API",
    version="0.1.0",
)


@app.get("/api/health", tags=["health"])
async def health() -> dict[str, str]:
    return {"status": "ok"}
