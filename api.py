from flask import Flask, request, jsonify
import tasks

app = Flask(__name__)


@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    task = tasks.add_task(data["title"], data.get("priority", "medium"))
    return jsonify(task), 201


@app.route("/tasks/active", methods=["GET"])
def active_tasks():
    return jsonify(tasks.get_active_tasks()), 200


@app.route("/tasks/<int:task_id>/complete", methods=["POST"])
def complete(task_id):
    task = tasks.complete_task(task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    return jsonify(task), 200


if __name__ == "__main__":
    app.run(debug=True)
