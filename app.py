from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/', methods=['GET'])
def index():
    return jsonify({
        'message': 'Hello, World!'
    })

@app.route('/todos', methods=['GET'])
def get_todos():
    """
    Get all todos. Supports optional filtering by completion status.

    Query Parameters:
        completed (optional): Filter by completion status ('true' or 'false')

    Returns:
        JSON response with list of todos

    Example responses:
        GET /todos:
        {
            "todos": [
                {"id": 1, "title": "Buy groceries", "completed": false},
                {"id": 2, "title": "Write code", "completed": true}
            ]
        }

        GET /todos?completed=true:
        {
            "todos": [
                {"id": 2, "title": "Write code", "completed": true}
            ]
        }
    """
    # TODO: Implement this endpoint
    pass

@app.route('/todos', methods=['POST'])
def create_todo():
    """
    Create a new todo.

    Expected request body:
        {
            "title": "Todo title",
            "completed": false  (optional, defaults to false)
        }

    Returns:
        JSON response with the created todo

    Example response:
        {
            "todo": {"id": 3, "title": "New todo", "completed": false}
        }
    """
    # TODO: Implement this endpoint
    pass

@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """
    Update an existing todo.

    Expected request body:
        {
            "title": "Todo title",
            "completed": false  (optional, defaults to false)
        }

    Returns:
        JSON response with the updated todo

    Example response:
        {
            "todo": {"id": 3, "title": "Updated todo", "completed": true}
        }
    """
    # TODO: Implement this endpoint
    pass


@app.route('/todos/search', methods=['GET'])
def search_todos():
    """
    Search todos by title (case-insensitive).

    Query Parameters:
        q (required): Search query string

    Returns:
        JSON response with matching todos

    Example response for GET /todos/search?q=groceries:
        {
            "todos": [
                {"id": 1, "title": "Buy groceries", "completed": false}
            ]
        }
    """
    # TODO: Implement this endpoint
    pass



if __name__ == '__main__':
    app.run(debug=True)
