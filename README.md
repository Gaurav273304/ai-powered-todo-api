# TaskMind API

# TaskMind API

A RESTful task management API built with Python and FastAPI,
with planned AI-powered features such as natural language task
creation, priority suggestions, and task decomposition.

## Current Features

- FastAPI application setup
- Root endpoint
- Health check endpoint
- HTTP error response testing
- Automated API testing using Pytest and TestClient

## Tech Stack

| Technology   | Purpose                           |
| ------------ | --------------------------------- |
| Python       | Core programming language         |
| FastAPI      | REST API development              |
| Uvicorn      | ASGI web server                   |
| Pytest       | Automated testing                 |
| HTTPX        | HTTP client used by TestClient    |
| Git & GitHub | Version control and collaboration |


## Project Structure

```text
ai-powered-todo-api/
├── tests/
│   └── test_main.py
├── .gitignore
├── main.py
├── requirements.txt
├── requirements-dev.txt
└── README.md
```
## Prerequisites

- Python (tested with Python 3.15.2)
- pip
- Git

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Gaurav273304/ai-powered-todo-api.git
cd ai-powered-todo-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### 5. Run the application

```bash
python -m uvicorn main:app --reload
```

### 6. Access the API

| Service     | URL                         |
| ----------- | --------------------------- |
| Application | http://127.0.0.1:8000       |
| Swagger UI  | http://127.0.0.1:8000/docs  |
| ReDoc       | http://127.0.0.1:8000/redoc |

## API Endpoints

| Method | Endpoint  | Description                            | Status Code |
| ------ | --------- | -------------------------------------- | ----------- |
| GET    | `/`       | Welcome message and documentation link | 200         |
| GET    | `/health` | Application health status              | 200         |

### Root Endpoint

`GET /`

Example response

```json
{
    "message": "Welcome to TaskMind API",
    "docs": "/docs"
}
```

### Health Check Endpoint

`GET /health`

Example response

```json
{
    "status": "healthy",
    "service": "TaskMind API",
    "version": "1.0.0"
}
```

## Running Tests

Run the automated API tests using Pytest.

```bash
python -m pytest -v
```

Current test coverage includes

- Root endpoint response
- Health check endpoint response
- 404 Not Found
- 405 Method Not Allowed

## Future Roadmap

- [ ] CRUD operations for tasks
- [ ] Request validation using Pydantic
- [ ] PostgreSQL database integration
- [ ] SQLAlchemy ORM
- [ ] Database migrations using Alembic
- [ ] User authentication and authorization
- [ ] Task filtering, searching and pagination
- [ ] AI-powered task creation
- [ ] Automatic priority suggestions
- [ ] Task decomposition using LLMs
- [ ] Docker containerization
- [ ] CI/CD pipeline
- [ ] Cloud deployment
- [ ] Task priority and deadline management
- [ ] Daily task summarization using LLMs
- [ ] Structured logging and error handling
- [ ] Integration testing