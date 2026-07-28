# Employee Analytics API

A Dockerized FastAPI application that ingests employee CSV data, cleans and processes it using Pandas, stores records in PostgreSQL, and provides analytics through REST APIs with Redis caching.

## Tech Stack

- **Backend:** FastAPI
- **Database:** PostgreSQL 16
- **Cache:** Redis 7
- **Data Processing:** Pandas
- **Containerization:** Docker + Docker Compose
- **Testing:** Pytest


# Architecture

```
                 Client
                   |
                   |
              FastAPI API
                   |
        -----------------------
        |                     |
   PostgreSQL              Redis
   Database                Cache
        |
        |
   Pandas Analytics
   Data Processing
```

## Application Flow

```
CSV Upload
    |
    ↓
FastAPI Endpoint
    |
    ↓
Pandas Cleaning Pipeline
    |
    ├── Remove duplicates
    ├── Handle missing values
    ├── Convert data types
    |
    ↓
PostgreSQL Storage
    |
    ↓
Analytics Generation
    |
    ↓
Redis Cache (TTL: 5 minutes)
```


# Project Structure

```
employee-analytics-api/

├── app/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── database.py
│   ├── analytics.py
│   ├── cache.py
│   ├── utils.py
│   └── routers/
│
├── tests/
│
├── uploads/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env
└── README.md
```


# Features

## Data Upload

Upload employee CSV files.

Endpoint:

```
POST /data/upload
```

Features:

- CSV validation
- Pandas preprocessing
- Duplicate removal
- Missing value handling
- Data type conversion
- PostgreSQL storage


## Data Retrieval

Get employee records with pagination and filters.

Endpoint:

```
GET /data
```

Query parameters:

```
page
per_page
department
status
```


Get single employee:

```
GET /data/{id}
```


## Analytics

Department summary:

```
GET /analytics/summary
```

Provides:

- Employee count
- Average salary
- Total salary spend


Hiring trends:

```
GET /analytics/trends
```

Provides monthly hiring trends using Pandas resampling.


## Health Monitoring

Endpoint:

```
GET /health
```

Checks:

- FastAPI status
- PostgreSQL connectivity
- Redis connectivity


# Running the Application

## Requirements

Install:

- Docker
- Docker Compose


## Start Application

Build and start containers:

```bash
docker compose up --build
```


Application will run at:

```
http://localhost:8000
```


API documentation:

```
http://localhost:8000/docs
```


# Environment Variables

Create a `.env` file:

```
POSTGRES_USER=postgres
POSTGRES_PASSWORD=password
POSTGRES_DB=employee_db

DATABASE_URL=postgresql://postgres:password@db:5432/employee_db

REDIS_URL=redis://redis:6379

API_PORT=8000
```


# Running Tests

Execute:

```bash
pytest
```

The project contains tests covering:

- Upload API
- Data retrieval
- Validation errors
- Analytics endpoints
- Health checks


# Docker Services

The application runs as a multi-container stack:

| Service | Purpose |
|---|---|
| FastAPI | REST API server |
| PostgreSQL | Persistent employee data storage |
| Redis | Analytics caching |


# API Documentation

Interactive Swagger documentation:

```
http://localhost:8000/docs
```


# Author

Employee Analytics API Project