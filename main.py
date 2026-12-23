from fastapi import FastAPI

app = FastAPI(
    title="TaskMind API",
    description="AI-powered task management REST API",
    version="1.0.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": app.title,
        "version": app.version,
    }


@app.get("/")
def root():
    return {
        "message": "Welcome to TaskMind API",
        "docs": "/docs",
    }
