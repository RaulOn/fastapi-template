from fastapi import FastAPI

app = FastAPI(title="FastAPI Project", version="1.0.0")


@app.get("/")
async def root():
    """Root endpoint returning a welcome message."""
    return {"message": "Welcome to FastAPI"}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
