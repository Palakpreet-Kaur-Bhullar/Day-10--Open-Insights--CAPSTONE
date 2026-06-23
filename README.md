# TaskFlow

A small task-management API.

## Endpoints

- `POST /tasks` — create a task (body: `{"title": "..."}`)
- `GET /tasks/active` — list tasks that are not done
- `POST /tasks/<id>/complete` — mark a task complete

## Run

    pip install -r requirements.txt
    python api.py

## Test

    pytest
