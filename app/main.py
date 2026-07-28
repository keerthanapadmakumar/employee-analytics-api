from fastapi import FastAPI

from .routers import data, analytics, health


app = FastAPI(
    title="Employee Analytics API",
    version="1.0.0"
)


app.include_router(data.router)
app.include_router(analytics.router)
app.include_router(health.router)


@app.get("/")
def root():
    return {
        "message": "Employee Analytics API is running!"
    }