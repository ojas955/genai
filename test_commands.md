# CodeCraftHub API Test Commands

## Add a New Course (POST)
```bash
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Python Basics",
    "description": "Learn Python fundamentals including variables and loops",
    "target_date": "2025-12-31",
    "status": "Not Started"
  }'
```

## Get All Courses (GET)
```bash
curl http://localhost:5000/api/courses
```

## Get Specific Course (GET)
```bash
curl http://localhost:5000/api/courses/1
```

## Update Course (PUT)
```bash
curl -X PUT http://localhost:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "In Progress"
  }'
```

## Delete Course (DELETE)
```bash
curl -X DELETE http://localhost:5000/api/courses/1
```

## Error: Missing Required Fields
```bash
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Incomplete Course"
  }'
```

## Error: Invalid Status Value
```bash
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test Course",
    "description": "Test",
    "target_date": "2025-12-31",
    "status": "Invalid Status"
  }'
```

## Error: Course Not Found
```bash
curl http://localhost:5000/api/courses/999
```
