# Todo List API - Coding Interview

A Flask-based REST API for managing a todo list.

## Setup

1. Create and activate a Python virtual environment:
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

The server will start on `http://localhost:5000`

## API Endpoints

### GET /todos
Retrieve all todos. Supports optional filtering by completion status.

**Query Parameters (Optional):**
- `completed` - Filter by completion status (`true` or `false`)

**Examples:**
- `GET /todos` - Get all todos
- `GET /todos?completed=true` - Get only completed todos
- `GET /todos?completed=false` - Get only incomplete todos

**Response:**
```json
{
    "todos": [
        {"id": 1, "title": "Buy groceries", "completed": false},
        {"id": 2, "title": "Write code", "completed": true}
    ]
}
```

### POST /todos
Create a new todo.

**Request Body:**
```json
{
    "title": "Todo title",
    "completed": false
}
```

**Response:**
```json
{
    "todo": {"id": 3, "title": "New todo", "completed": false}
}
```

### Bonus: GET /todos/search
Search todos by title (case-insensitive).

**Query Parameters:**
- `q` - Search query string (required)

**Example:**
- `GET /todos/search?q=groceries` - Search for todos containing "groceries"

**Response:**
```json
{
    "todos": [
        {"id": 1, "title": "Buy groceries", "completed": false}
    ]
}
```

## Implementation Notes

You are free to choose any backend storage solution:
- In-memory list/dictionary
- SQLite database
- JSON file
- Pickle file
- Any other approach you prefer

The stubs in `app.py` need to be implemented to make the API functional.
