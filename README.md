# DebugDesk AI

DebugDesk AI is a technical support and troubleshooting platform designed to simulate real-world support workflows.

The project focuses on backend engineering, ticket management, debugging practices, database modeling and future AI-assisted support features.

## Features

### Ticket Management

* Create tickets
* List tickets
* Retrieve tickets by ID
* Update tickets
* Delete tickets

### Ticket Comments

* Add comments to tickets
* List comments by ticket
* Ticket-to-comment relationship

### API

* REST API built with FastAPI
* Automatic Swagger/OpenAPI documentation

## Tech Stack

### Backend

* Python
* FastAPI
* SQLAlchemy
* Pydantic
* Uvicorn

### Database

* SQLite

## Architecture

The project follows a layered architecture:

```text
API
Services
Repositories
Models
Database
```

## Project Structure

```text
backend/
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── repositories/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── tests/
└── requirements.txt
```

## Running Locally

Enter the backend directory:

```bash
cd backend
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Run the API:

```bash
uvicorn app.main:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## Roadmap

### Completed

* FastAPI setup
* Ticket CRUD
* Ticket comments module

### Planned

* Ticket history
* File and log uploads
* PostgreSQL migration
* Docker support
* Redis integration
* AI ticket classification
* RAG knowledge base
* Deployment

## Goal

Build a realistic support platform while learning backend development, software architecture, debugging workflows and AI integration.

## Author

**Danilo Augusto Salvego dos Santos**

GitHub: [AugustoSalvego](https://github.com/AugustoSalvego)