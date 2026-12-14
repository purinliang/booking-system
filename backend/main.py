import asyncio

import psycopg
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Booking System")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/ready", responses={503: {"description": "Database unavailable"}})
async def readiness() -> dict[str, str]:
    try:
        async with asyncio.timeout(2):
            async with await psycopg.AsyncConnection.connect(autocommit=True) as connection:
                await connection.execute("SELECT 1")
    except (psycopg.Error, TimeoutError):
        raise HTTPException(status_code=503, detail="Database unavailable") from None

    return {"status": "ok"}
