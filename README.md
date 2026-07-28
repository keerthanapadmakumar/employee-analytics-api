# Employee Analytics API

## Tech Stack

- FastAPI
- PostgreSQL
- Redis
- Pandas
- Docker

## Features

- CSV Upload
- Data Cleaning
- PostgreSQL Storage
- Analytics
- Redis Cache
- Health Check

## Architecture

Client
↓
FastAPI
↓
PostgreSQL
↓
Redis
↓
Pandas

## Run

```bash
docker compose up --build
```

## API Docs

http://localhost:8000/docs

## Run Tests

```bash
pytest
```