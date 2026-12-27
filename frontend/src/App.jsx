import React, { useEffect, useState } from "react";

export default function App() {
  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");
  const [error, setError] = useState("");

  async function api(path, options) {
    const response = await fetch(`/api${path}`, options);

    if (!response.ok) {
      throw new Error(`Request failed: ${response.status}`);
    }

    return response.json();
  }

  async function loadTasks() {
    try {
      setTasks(await api("/tasks"));
      setError("");
    } catch (err) {
      setError(err.message);
    }
  }

  useEffect(() => {
    loadTasks();
  }, []);

  async function addTask(event) {
    event.preventDefault();

    if (!title.trim()) return;

    try {
      await api("/tasks", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title })
      });

      setTitle("");
      await loadTasks();
    } catch (err) {
      setError(err.message);
    }
  }

  async function toggleTask(task) {
    try {
      await api(`/tasks/${task.id}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ completed: !task.completed })
      });

      await loadTasks();
    } catch (err) {
      setError(err.message);
    }
  }

  async function deleteTask(id) {
    try {
      await api(`/tasks/${id}`, { method: "DELETE" });
      await loadTasks();
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <main style={{
      maxWidth: 600,
      margin: "60px auto",
      padding: 24,
      fontFamily: "Arial, sans-serif"
    }}>
      <h1>Docker Task Manager v1.1</h1>
      <p>React + Flask + PostgreSQL</p>

      <form onSubmit={addTask}>
        <input
          value={title}
          onChange={e => setTitle(e.target.value)}
          placeholder="Enter a task"
          maxLength={255}
          required
        />
        <button type="submit">Add Task</button>
      </form>

      {error && <p role="alert" style={{ color: "red" }}>{error}</p>}

      <ul>
        {tasks.map(task => (
          <li key={task.id} style={{ marginTop: 15 }}>
            <input
              type="checkbox"
              checked={task.completed}
              onChange={() => toggleTask(task)}
            />

            <span style={{
              margin: 10,
              textDecoration: task.completed ? "line-through" : "none"
            }}>
              {task.title}
            </span>

            <button onClick={() => deleteTask(task.id)}>
              Delete
            </button>
          </li>
        ))}
      </ul>
    </main>
  );
}
