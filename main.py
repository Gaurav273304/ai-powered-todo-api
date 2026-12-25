from fastapi import FastAPI

app = FastAPI(
    title="TaskMind API",
    description="Task management REST API with planned AI-powered features",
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
        "message": f"Welcome to {app.title}",
        "docs": app.docs_url,
    }
