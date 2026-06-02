#!/bin/sh
set -e

echo "Running Alembic migrations..."
alembic upgrade head

echo "Seed data will be loaded by the application on first startup."

echo "Starting uvicorn..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
