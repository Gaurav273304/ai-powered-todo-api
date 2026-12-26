from fastapi import FastAPI

app = FastAPI(
    title="TaskMind API",
    description="Task management REST API with planned AI-powered features",
    version="1.0.0",
)


tasks = [
    {
        "id": 1,
        "title": "Learn FastAPI",
        "completed": False,
    },
    {
        "id": 2,
        "title": "Build a simple API",
        "completed": False,
    },
    {
        "id": 3,
        "title": "Test the API",
        "completed": False,
    },
]  # In-memory storage for tasks


@app.get("/tasks")
def get_tasks():
    return tasks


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
