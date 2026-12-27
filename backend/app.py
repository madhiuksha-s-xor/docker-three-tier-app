import os
import time

import psycopg2
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "database"),
        database=os.getenv("DB_NAME", "taskdb"),
        user=os.getenv("DB_USER", "taskuser"),
        password=os.environ["DB_PASSWORD"],
        connect_timeout=5
    )


@app.get("/health")
def health():
    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT 1")
        return jsonify(status="healthy"), 200
    except Exception:
        return jsonify(status="unhealthy"), 503


@app.get("/tasks")
def get_tasks():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, title, completed FROM tasks ORDER BY id"
            )
            rows = cursor.fetchall()

    return jsonify([
        {"id": row[0], "title": row[1], "completed": row[2]}
        for row in rows
    ])


@app.post("/tasks")
def add_task():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "")

    if not isinstance(title, str) or not title.strip():
        return jsonify(error="Task title is required"), 400

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO tasks (title) VALUES (%s) RETURNING id",
                (title.strip(),)
            )
            task_id = cursor.fetchone()[0]

    return jsonify(id=task_id, title=title.strip(), completed=False), 201


@app.patch("/tasks/<int:task_id>")
def update_task(task_id):
    data = request.get_json(silent=True) or {}
    completed = data.get("completed")

    if not isinstance(completed, bool):
        return jsonify(error="completed must be boolean"), 400

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE tasks SET completed=%s WHERE id=%s RETURNING id",
                (completed, task_id)
            )
            updated = cursor.fetchone()

    if not updated:
        return jsonify(error="Task not found"), 404

    return jsonify(message="Task updated")


@app.delete("/tasks/<int:task_id>")
def delete_task(task_id):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM tasks WHERE id=%s RETURNING id",
                (task_id,)
            )
            deleted = cursor.fetchone()

    if not deleted:
        return jsonify(error="Task not found"), 404

    return jsonify(message="Task deleted")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
