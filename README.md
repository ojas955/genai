# CodeCraftHub

CodeCraftHub is a simple personalized learning platform for developers to track courses they want to learn. It focuses on REST API fundamentals using Flask and JSON file storage.

## Features
- Create, read, update, and delete courses
- JSON file persistence in `courses.json`
- Input validation and clear error responses
- Beginner-friendly structure and comments

## Project Structure
```
codecrafthub/
  app.py
  courses.json
  requirements.txt
  README.md
```

## Installation
1. Create and activate a virtual environment.
2. Install dependencies.

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

## Run the Application
```bash
python app.py
```

## API Endpoints
- `POST /api/courses` - Add a new course
- `GET /api/courses` - Get all courses
- `GET /api/courses/<id>` - Get a specific course
- `PUT /api/courses/<id>` - Update a course
- `DELETE /api/courses/<id>` - Delete a course

## Sample Requests
```bash
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2025-12-31",
    "status": "Not Started"
  }'
```

```bash
curl http://localhost:5000/api/courses
```

## Testing Instructions
Use the curl commands in this README to test success and error scenarios.

## Troubleshooting
- If you see a file error, check file permissions for `courses.json`.
- If the port is in use, stop the other service or change the port in `app.py`.
