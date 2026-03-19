from flask import Flask, jsonify, request
app = Flask(__name__)

todos = [
    { "label": "My first task", "done": False },
    { "label": "My second task", "done": False }
]

@app.route('/myroute')
def hello_world():
    return 'Hello World!'

@app.route('/todos')
def get_todos():
    json_text = jsonify(todos)
    return json_text

@app.route('/todos', methods=['POST'])
def add_new_todo():
    request_body = request.json
    
    if not request_body:
        return jsonify({"msg": "Debes enviar un JSON valido"}), 400
    
    todos.append(request_body)
    print("Incoming request with the following body", request_body)
    return jsonify(todos), 200

@app.route('/todos/<int:position>', methods=['DELETE'])
def delete_todo(position):
    print("This is the position to delete:", position)
    todos.remove(todos[position])
    return jsonify(todos), 200








if __name__ == '__main__':
  app.run(host='0.0.0.0', port=5000, debug=True)