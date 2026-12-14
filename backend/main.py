from fastapi import FastAPI

app = FastAPI(title="Booking System")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
