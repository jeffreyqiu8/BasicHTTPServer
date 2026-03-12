# Simple Python HTTP Server

A minimal HTTP server with routing, JSON responses, and logging.

## Running the Server

```bash
python server.py
```

The server starts on `http://localhost:8000`

## Available Routes

- `GET /` - Welcome message
- `GET /health` - Health check endpoint
- `GET /users` - Returns a list of users
- `POST /echo` - Echoes back the JSON you send

## Testing Examples

```bash
# Test GET requests
curl http://localhost:8000/
curl http://localhost:8000/health
curl http://localhost:8000/users

# Test POST request
curl -X POST http://localhost:8000/echo \
  -H "Content-Type: application/json" \
  -d '{"name": "John", "age": 30}'
```
